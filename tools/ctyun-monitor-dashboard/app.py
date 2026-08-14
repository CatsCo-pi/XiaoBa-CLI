#!/usr/bin/env python3
"""Loopback-only CTYun instance load dashboard.

V1 intentionally keeps collection read-only. Guest metrics are collected over an
approved SSH path; secrets stay in the server process and never enter API data.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import hmac
import json
import os
import re
import stat
import subprocess
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from collections import deque
from dataclasses import dataclass, field
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
DEFAULT_CONFIG = Path(os.environ.get("CTYUN_MONITOR_CONFIG", ROOT / "config.json"))
MAX_OUTPUT_BYTES = 1_000_000
TARGET_RE = re.compile(r"^[a-z_][a-z0-9_.-]{0,31}@[A-Za-z0-9][A-Za-z0-9.:-]{0,253}$", re.I)
FORBIDDEN_CONFIG_KEYS = re.compile(r"pass(word)?|secret|token|private.?key|access.?key|authorization", re.I)
API_ORIGIN = "https://monitor-global.ctapi.ctyun.cn"
API_METRICS = [
    "cpu_util", "mem_util", "free_memory", "used_memory",
    "pused_disk_space_on", "used_disk_space_on", "free_disk_space_on",
    "total_disk_space_on", "disk_read_bytes_rate", "disk_write_bytes_rate",
    "processor_load_1_min_average_per_core",
]


class OfficialApiError(RuntimeError):
    """A safe, fixed-code official API failure."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code

REMOTE_SCRIPT = r'''set -eu
export LC_ALL=C
now=$(date +%s)
host=$(hostname 2>/dev/null || printf unknown)
uptime=$(cut -d. -f1 /proc/uptime)
load1=$(cut -d' ' -f1 /proc/loadavg)
read _ u1 n1 s1 i1 w1 q1 z1 t1 _ < /proc/stat
sleep 1
read _ u2 n2 s2 i2 w2 q2 z2 t2 _ < /proc/stat
busy1=$((u1+n1+s1+q1+z1+t1)); busy2=$((u2+n2+s2+q2+z2+t2))
total1=$((busy1+i1+w1)); total2=$((busy2+i2+w2))
printf 'META\t%s\t%s\t%s\t%s\t%s\n' "$now" "$host" "$uptime" "$load1" "$((busy2-busy1))/$((total2-total1))"
awk '/^MemTotal:/{t=$2}/^MemAvailable:/{a=$2}END{printf "MEM\t%d\t%d\n",t*1024,a*1024}' /proc/meminfo
for stat in /sys/block/*/stat; do
  [ -r "$stat" ] || continue
  dev=${stat%/stat}; dev=${dev##*/}
  set -- $(cat "$stat")
  printf 'BLOCK\t%s\t%s\t%s\n' "$dev" "$3" "$7"
done
df -Pk -x tmpfs -x devtmpfs -x squashfs 2>/dev/null | awk 'NR>1 {used=$3*1024; total=$2*1024; avail=$4*1024; pct=$5; sub(/%/,"",pct); mount=$6; for(i=7;i<=NF;i++) mount=mount " " $i; printf "FS\t%s\t%d\t%d\t%d\t%s\n", mount,total,used,avail,pct}'
'''


@dataclass(frozen=True)
class InstanceConfig:
    id: str
    name: str
    region: str
    region_id: str
    public_ip: str
    ssh_target: str = ""
    source: str = "guest_ssh"


@dataclass
class RuntimeState:
    config: dict[str, Any]
    lock: threading.Lock = field(default_factory=threading.Lock)
    instances: dict[str, dict[str, Any]] = field(default_factory=dict)
    history: dict[str, deque[dict[str, Any]]] = field(default_factory=dict)
    previous_blocks: dict[str, tuple[float, int, int]] = field(default_factory=dict)
    api_catalogue: dict[str, tuple[float, bool]] = field(default_factory=dict)
    xiaoba_runtime: dict[str, Any] = field(default_factory=dict)
    xiaoba_runtime_by_instance: dict[str, dict[str, Any]] = field(default_factory=dict)
    agent_history: deque[dict[str, Any]] = field(default_factory=deque)
    previous_agent_cpu: tuple[float, int] | None = None
    last_cycle_at: str | None = None
    cycle_lock: threading.Lock = field(default_factory=threading.Lock)
    running: bool = True


def iso_utc(timestamp: float | None = None) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(timestamp or time.time()))


def load_config(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    reject_secret_fields(raw)
    interval = int(raw.get("pollIntervalSeconds", 15))
    if not 5 <= interval <= 300:
        raise ValueError("pollIntervalSeconds must be between 5 and 300")
    history_points = int(raw.get("historyPoints", 120))
    if not 10 <= history_points <= 1440:
        raise ValueError("historyPoints must be between 10 and 1440")
    instances = raw.get("instances")
    if not isinstance(instances, list) or not instances:
        raise ValueError("instances must be a non-empty list")
    snapshot_file = raw.get("cloudAssistantSnapshotFile")
    if snapshot_file is not None:
        if not isinstance(snapshot_file, str) or not snapshot_file.strip():
            raise ValueError("cloudAssistantSnapshotFile must be a non-empty string")
        if not Path(snapshot_file).expanduser().is_absolute():
            raise ValueError("cloudAssistantSnapshotFile must be absolute")
        raw["cloudAssistantSnapshotFile"] = str(Path(snapshot_file).expanduser())
    instance_ids: set[str] = set()
    for item in instances:
        parsed = InstanceConfig(**item)
        if parsed.id in instance_ids:
            raise ValueError(f"duplicate instance id: {parsed.id}")
        instance_ids.add(parsed.id)
        if parsed.source not in {"guest_ssh", "guest_local", "auto", "official_api"}:
            raise ValueError(f"invalid source for {parsed.id}")
        if parsed.source in {"guest_ssh", "auto"} and not TARGET_RE.fullmatch(parsed.ssh_target):
            raise ValueError(f"invalid ssh_target for {parsed.id}")
        if parsed.source in {"guest_local", "official_api"} and parsed.ssh_target:
            raise ValueError(f"ssh_target must be empty for local collector {parsed.id}")
    raw["pollIntervalSeconds"] = interval
    raw["historyPoints"] = history_points
    return raw


def reject_secret_fields(value: Any, path: str = "config") -> None:
    if isinstance(value, dict):
        for key, child in value.items():
            if FORBIDDEN_CONFIG_KEYS.search(str(key)):
                raise ValueError(f"secret-like field is forbidden in dashboard config: {path}.{key}")
            reject_secret_fields(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            reject_secret_fields(child, f"{path}[{index}]")


def parse_ratio(value: str) -> float:
    numerator, denominator = value.split("/", 1)
    den = int(denominator)
    return round(int(numerator) * 100 / den, 2) if den > 0 else 0.0


def parse_guest_output(text: str) -> dict[str, Any]:
    result: dict[str, Any] = {"filesystems": [], "blocks": []}
    for raw_line in text.splitlines():
        fields = raw_line.split("\t")
        kind = fields[0] if fields else ""
        if kind == "META" and len(fields) == 6:
            result.update({
                "observed_epoch": int(fields[1]),
                "hostname": fields[2][:128],
                "uptime_seconds": int(fields[3]),
                "load1": float(fields[4]),
                "cpu_percent": parse_ratio(fields[5]),
            })
        elif kind == "MEM" and len(fields) == 3:
            total, available = int(fields[1]), int(fields[2])
            result.update({
                "memory_total_bytes": total,
                "memory_available_bytes": available,
                "memory_used_percent": round((total - available) * 100 / total, 2) if total else 0.0,
            })
        elif kind == "BLOCK" and len(fields) == 4:
            result["blocks"].append({
                "device": fields[1][:128],
                "read_sectors": int(fields[2]),
                "write_sectors": int(fields[3]),
            })
        elif kind == "FS" and len(fields) == 6:
            result["filesystems"].append({
                "mount": fields[1][:512],
                "total_bytes": int(fields[2]),
                "used_bytes": int(fields[3]),
                "available_bytes": int(fields[4]),
                "used_percent": float(fields[5]),
            })
    required = {"observed_epoch", "hostname", "load1", "cpu_percent", "memory_used_percent"}
    missing = sorted(required.difference(result))
    if missing:
        raise ValueError("collector output missing fields: " + ", ".join(missing))
    return result


def parse_systemd_show(text: str) -> dict[str, Any]:
    values: dict[str, str] = {}
    for line in text.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            values[key] = value

    def integer(name: str) -> int | None:
        value = values.get(name, "")
        return int(value) if value.isdigit() else None

    return {
        "active_state": values.get("ActiveState") or "unknown",
        "sub_state": values.get("SubState") or "unknown",
        "main_pid": integer("MainPID"),
        "memory_current_bytes": integer("MemoryCurrent"),
        "memory_peak_bytes": integer("MemoryPeak"),
        "cpu_usage_nanoseconds": integer("CPUUsageNSec"),
        "tasks_current": integer("TasksCurrent"),
        "restarts": integer("NRestarts"),
        "active_since": values.get("ActiveEnterTimestamp") or None,
    }


def parse_xiaoba_journal(text: str, window_seconds: int = 3600) -> dict[str, Any]:
    started = completed = failed = retries = tools = 0
    input_tokens = output_tokens = 0
    latencies: list[int] = []
    for line in text.splitlines():
        if "调用AI推理" in line:
            started += 1
        latency = re.search(r"AI推理完成.*?耗时:\s*(\d+)ms", line)
        if latency:
            completed += 1
            latencies.append(int(latency.group(1)))
        tokens = re.search(r"AI返回 tokens:\s*(\d+)\+(\d+)=", line)
        if tokens:
            input_tokens += int(tokens.group(1))
            output_tokens += int(tokens.group(2))
        if "执行工具:" in line:
            tools += 1
        if re.search(r"\[ERROR\].*API\s*调用失败", line):
            failed += 1
        if re.search(r"\[WARN\].*API\s*调用失败.*重试", line):
            retries += 1
    sorted_latencies = sorted(latencies)
    p95 = None
    if sorted_latencies:
        index = max(0, (95 * len(sorted_latencies) + 99) // 100 - 1)
        p95 = sorted_latencies[index]
    finished = completed + failed
    return {
        "windowSeconds": window_seconds,
        "started": started,
        "completed": completed,
        "failed": failed,
        "retries": retries,
        "inFlightEstimate": max(0, started - completed - failed),
        "successRatePercent": round(completed * 100 / finished, 2) if finished else None,
        "averageLatencyMs": round(sum(latencies) / len(latencies)) if latencies else None,
        "p95LatencyMs": p95,
        "inputTokens": input_tokens,
        "outputTokens": output_tokens,
        "totalTokens": input_tokens + output_tokens,
        "toolExecutions": tools,
    }


def collect_xiaoba_runtime(state: RuntimeState, observed: float, host_metrics: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    fields = [
        "ActiveState", "SubState", "MainPID", "MemoryCurrent", "MemoryPeak",
        "CPUUsageNSec", "TasksCurrent", "NRestarts", "ActiveEnterTimestamp",
    ]
    show = subprocess.run(
        ["systemctl", "show", "xiaoba-dashboard.service", *[f"-p{name}" for name in fields]],
        text=True, capture_output=True, timeout=4, check=False,
    )
    if show.returncode != 0:
        raise RuntimeError("xiaoba_systemd_unavailable")
    unit = parse_systemd_show(show.stdout)

    journal = subprocess.run(
        ["journalctl", "-u", "xiaoba-dashboard.service", "--since=-1 hour", "-n", "5000", "--no-pager", "--quiet", "-o", "cat"],
        text=True, capture_output=True, timeout=12, check=False,
    )
    journal_text = journal.stdout if journal.returncode == 0 else ""
    if len(journal_text.encode("utf-8", errors="replace")) > MAX_OUTPUT_BYTES:
        journal_text = journal_text.encode("utf-8", errors="replace")[-MAX_OUTPUT_BYTES:].decode("utf-8", errors="replace")
    calls = parse_xiaoba_journal(journal_text)

    endpoint: dict[str, Any] = {"ok": False, "version": None}
    try:
        with urlopen("http://127.0.0.1:3800/api/status", timeout=2) as response:
            payload = json.loads(response.read(MAX_OUTPUT_BYTES).decode("utf-8"))
            endpoint = {"ok": bool(payload.get("ok")), "version": str(payload.get("version") or "") or None}
    except Exception:
        pass

    cpu_ns = unit.get("cpu_usage_nanoseconds")
    with state.lock:
        previous = state.previous_agent_cpu
        if cpu_ns is not None:
            state.previous_agent_cpu = (observed, cpu_ns)
    cpu_percent = None
    if previous and cpu_ns is not None and observed > previous[0] and cpu_ns >= previous[1]:
        cpu_percent = round((cpu_ns - previous[1]) / ((observed - previous[0]) * 1_000_000_000) * 100, 2)

    memory_current = unit.get("memory_current_bytes")
    memory_total = host_metrics.get("memory_total_bytes")
    memory_share = round(memory_current * 100 / memory_total, 2) if memory_current is not None and memory_total else None
    active = unit.get("active_state") == "active" and unit.get("sub_state") == "running" and endpoint["ok"]
    reasons: list[str] = []
    recommendation = "暂无优化必要"
    health = "healthy" if active else "warning"
    if not active:
        recommendation = "先恢复服务可用性"
        reasons.append("systemd 或本地状态接口未就绪")
    if cpu_percent is not None and cpu_percent >= 75:
        health = "warning"; recommendation = "建议分析高CPU路径"; reasons.append("Agent 单核CPU占用达到75%")
    if memory_share is not None and memory_share >= 25:
        health = "warning"; recommendation = "建议分析内存增长"; reasons.append("Agent 内存达到主机内存的25%")
    if calls["failed"] >= 3:
        health = "warning"; recommendation = "建议优先排查调用失败"; reasons.append("最近1小时出现多次最终调用失败")
    if cpu_percent is None and active:
        recommendation = "等待第二个采样点"
        reasons.append("尚无CPU增量窗口")
    if not reasons:
        reasons.append("CPU、内存和调用失败均未触发阈值")

    history_point = {"at": iso_utc(observed), "cpu": cpu_percent, "memoryBytes": memory_current}
    with state.lock:
        state.agent_history.append(history_point)
        history = list(state.agent_history)

    observed_at = iso_utc(observed)
    agent = {
        "name": "小八进程资源", "entityType": "process", "serviceUnit": "xiaoba-dashboard.service", "health": health,
        "mainPid": unit.get("main_pid"), "cpuPercent": cpu_percent,
        "cpuTimeSeconds": round(cpu_ns / 1_000_000_000, 2) if cpu_ns is not None else None,
        "memoryCurrentBytes": memory_current, "memoryPeakBytes": unit.get("memory_peak_bytes"),
        "memorySharePercent": memory_share, "tasksCurrent": unit.get("tasks_current"),
        "restarts": unit.get("restarts"), "activeSince": unit.get("active_since"),
        "recommendation": recommendation, "recommendationReasons": reasons,
        "observedAt": observed_at, "history": history,
    }
    service = {
        "name": "CatsCo XiaoBa", "entityType": "service", "status": "healthy" if active else "warning",
        "source": "systemd+journald_aggregate", "version": endpoint.get("version"),
        "endpointOk": endpoint["ok"], "observedAt": observed_at, "stale": False,
        "calls": calls,
    }
    return service, agent


def collect_guest(config: InstanceConfig, timeout_seconds: int = 15) -> dict[str, Any]:
    fixture = os.environ.get("CTYUN_MONITOR_FIXTURE", "").strip()
    if fixture:
        return parse_guest_output(Path(fixture).read_text(encoding="utf-8"))

    if config.source == "guest_local":
        completed = subprocess.run(
            ["sh", "-s"],
            input=REMOTE_SCRIPT,
            text=True,
            capture_output=True,
            timeout=timeout_seconds,
            check=False,
        )
        if completed.returncode != 0:
            raise RuntimeError(f"local_exit_{completed.returncode}")
        encoded = completed.stdout.encode("utf-8", errors="replace")
        if len(encoded) > MAX_OUTPUT_BYTES:
            raise RuntimeError("collector_output_too_large")
        return parse_guest_output(completed.stdout)

    askpass = os.environ.get("CTYUN_MONITOR_SSH_ASKPASS", "").strip()
    identity = os.environ.get("CTYUN_MONITOR_SSH_IDENTITY", "").strip()
    if not askpass and not identity:
        raise RuntimeError("collector_unconfigured")

    command = [
        "ssh", "-T",
        "-o", "ConnectTimeout=8",
        "-o", "ConnectionAttempts=1",
        "-o", "ServerAliveInterval=5",
        "-o", "ServerAliveCountMax=1",
        "-o", "StrictHostKeyChecking=yes",
        "-o", "LogLevel=ERROR",
    ]
    if identity:
        command.extend(["-i", identity, "-o", "BatchMode=yes"])
    command.extend([config.ssh_target, "sh", "-s"])

    env = os.environ.copy()
    if askpass:
        env.update({"SSH_ASKPASS": askpass, "SSH_ASKPASS_REQUIRE": "force", "DISPLAY": env.get("DISPLAY", ":0")})
    completed = subprocess.run(
        command,
        input=REMOTE_SCRIPT,
        text=True,
        capture_output=True,
        timeout=timeout_seconds,
        env=env,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(f"ssh_exit_{completed.returncode}")
    encoded = completed.stdout.encode("utf-8", errors="replace")
    if len(encoded) > MAX_OUTPUT_BYTES:
        raise RuntimeError("collector_output_too_large")
    return parse_guest_output(completed.stdout)


def _mac(key: bytes | str, value: bytes | str) -> bytes:
    if isinstance(key, str):
        key = key.encode("utf-8")
    if isinstance(value, str):
        value = value.encode("utf-8")
    return hmac.new(key, value, hashlib.sha256).digest()


def _api_headers(access_key: str, secret_key: str, query: dict[str, str], body: bytes) -> dict[str, str]:
    eop_date = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    request_id = str(uuid.uuid4())
    query_string = urllib.parse.urlencode(sorted(query.items()), safe="")
    digest = hashlib.sha256(body).hexdigest()
    header_string = f"ctyun-eop-request-id:{request_id}\neop-date:{eop_date}\n"
    signature_string = f"{header_string}\n{query_string}\n{digest}"
    key = _mac(_mac(_mac(secret_key, eop_date), access_key), eop_date.split("T", 1)[0])
    signature = base64.b64encode(_mac(key, signature_string)).decode("ascii")
    return {
        "ctyun-eop-request-id": request_id, "eop-date": eop_date,
        "Eop-Authorization": f"{access_key} Headers=ctyun-eop-request-id;eop-date Signature={signature}",
        "Content-Type": "application/json", "User-Agent": "ctyun-monitor-dashboard/2",
    }


def _load_api_credentials() -> tuple[str, str]:
    value = os.environ.get("CTYUN_MONITOR_CREDENTIALS", "").strip()
    if not value:
        raise OfficialApiError("api_error")
    path = Path(value).expanduser()
    try:
        stat = path.stat()
        if not path.is_file() or stat.st_mode & 0o077:
            raise OfficialApiError("api_error")
        payload = json.loads(path.read_text(encoding="utf-8"))
        access_key, secret_key = payload["access_key"], payload["secret_key"]
        if not isinstance(access_key, str) or not isinstance(secret_key, str) or not access_key or not secret_key:
            raise OfficialApiError("api_error")
        return access_key, secret_key
    except OfficialApiError:
        raise
    except Exception:
        raise OfficialApiError("api_error") from None


def _official_request(path: str, query: dict[str, str] | None = None, payload: dict[str, Any] | None = None, timeout: float = 15) -> dict[str, Any]:
    query = query or {}
    body = json.dumps(payload, separators=(",", ":"), ensure_ascii=False).encode("utf-8") if payload is not None else b""
    access_key, secret_key = _load_api_credentials()
    url = API_ORIGIN + path
    if query:
        url += "?" + urllib.parse.urlencode(sorted(query.items()), safe="")
    request = urllib.request.Request(url, data=(body if payload is not None else None), headers=_api_headers(access_key, secret_key, query, body), method=("POST" if payload is not None else "GET"))
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read(MAX_OUTPUT_BYTES + 1)
            if len(raw) > MAX_OUTPUT_BYTES:
                raise OfficialApiError("api_error")
            result = json.loads(raw)
    except OfficialApiError:
        raise
    except Exception:
        raise OfficialApiError("api_error") from None
    if not isinstance(result, dict) or result.get("statusCode") not in (0, 800, "0", "800", "SUCCESS", "success"):
        raise OfficialApiError("api_error")
    return result


def region_supports_official(state: RuntimeState, region_id: str) -> bool:
    cached = state.api_catalogue.get(region_id)
    if cached and time.time() - cached[0] < 3600:
        return cached[1]
    result = _official_request("/v4/monitor/query-items", {"regionID": region_id, "itemType": "series", "ignoreItems": "false", "service": "ecs", "dimension": "ecs"})
    data = result.get("returnObj", {}).get("data", [])
    supported = any(
        dimension.get("dimension") == "ecs" and any(metric.get("name") in API_METRICS for metric in dimension.get("monitorItems", []))
        for service in data if isinstance(service, dict)
        for dimension in service.get("dimensions", []) if isinstance(dimension, dict)
    )
    state.api_catalogue[region_id] = (time.time(), supported)
    return supported


def _dimension(item: dict[str, Any], name: str) -> str | None:
    return next((str(value.get("value")) for value in item.get("dimensions", []) if value.get("name") == name), None)


def _bytes_per_second(item: dict[str, Any]) -> float:
    value = float(item["value"] or 0)
    unit = str(item.get("itemUnit", "Byte/s"))
    return value * {"KB/s": 1024, "MB/s": 1024 ** 2, "GB/s": 1024 ** 3}.get(unit, 1)


def parse_official_metrics(result: dict[str, Any], instance_id: str, now: float | None = None, max_age: float = 300) -> dict[str, Any]:
    items = result.get("returnObj", {}).get("itemList", [])
    items = [item for item in items if isinstance(item, dict) and _dimension(item, "uuid") == instance_id and item.get("timestamp") is not None]
    if not items:
        raise OfficialApiError("no_recent_data")
    observed = max(float(item["timestamp"]) for item in items)
    if (now or time.time()) - observed > max_age:
        raise OfficialApiError("no_recent_data")
    scalar = {item.get("itemName"): item for item in items if _dimension(item, "target_device") is None}
    files: dict[str, dict[str, Any]] = {}
    for item in items:
        mount = _dimension(item, "target_device")
        if mount:
            files.setdefault(mount, {})[str(item.get("itemName"))] = item.get("value")
    filesystems = []
    for mount, values in files.items():
        total = float(values.get("total_disk_space_on", 0) or 0)
        used = float(values.get("used_disk_space_on", 0) or 0)
        available = float(values.get("free_disk_space_on", 0) or 0)
        used_percent = float(values.get("pused_disk_space_on", used * 100 / total if total else 0) or 0)
        filesystems.append({"mount": mount, "total_bytes": total, "used_bytes": used, "available_bytes": available, "used_percent": used_percent})
    used_memory = float(scalar.get("used_memory", {}).get("value", 0) or 0)
    free_memory = float(scalar.get("free_memory", {}).get("value", 0) or 0)
    return {
        "observed_epoch": observed, "hostname": instance_id,
        "cpu_percent": float(scalar.get("cpu_util", {}).get("value", 0) or 0),
        "memory_used_percent": float(scalar.get("mem_util", {}).get("value", used_memory * 100 / (used_memory + free_memory) if used_memory + free_memory else 0) or 0),
        "memory_total_bytes": used_memory + free_memory, "memory_available_bytes": free_memory,
        "load1": float(scalar.get("processor_load_1_min_average_per_core", {}).get("value", 0) or 0),
        "uptime_seconds": None, "filesystems": filesystems,
        "disk_io": {
            "read_bytes_per_second": _bytes_per_second(scalar["disk_read_bytes_rate"]) if "disk_read_bytes_rate" in scalar else None,
            "write_bytes_per_second": _bytes_per_second(scalar["disk_write_bytes_rate"]) if "disk_write_bytes_rate" in scalar else None,
        },
    }


def collect_official(state: RuntimeState, config: InstanceConfig) -> dict[str, Any]:
    if not region_supports_official(state, config.region_id):
        raise OfficialApiError("region_unsupported")
    combined_items: list[dict[str, Any]] = []
    for offset in range(0, len(API_METRICS), 10):
        result = _official_request("/v4.2/monitor/query-latest-metric-data", payload={
            "regionID": config.region_id, "service": "ecs", "dimension": "ecs",
            "itemNameList": API_METRICS[offset:offset + 10],
            "dimensions": [{"name": "uuid", "value": [config.id]}],
        })
        items = (result.get("returnObj") or {}).get("itemList") or []
        if isinstance(items, list):
            combined_items.extend(item for item in items if isinstance(item, dict))
    return parse_official_metrics(
        {"returnObj": {"itemList": combined_items}}, config.id,
        max_age=max(300, state.config["pollIntervalSeconds"] * 4),
    )

def _safe_int(value: Any) -> int | None:
    try:
        return int(str(value))
    except (TypeError, ValueError):
        return None


def _safe_float(value: Any) -> float | None:
    try:
        return float(str(value))
    except (TypeError, ValueError):
        return None


def _snapshot_epoch(value: Any) -> float | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        return dt.datetime.fromisoformat(value.replace("Z", "+00:00")).timestamp()
    except ValueError:
        return None


def _load_cloud_assistant_entry(state: RuntimeState, instance_id: str) -> tuple[dict[str, Any], bool] | None:
    value = str(state.config.get("cloudAssistantSnapshotFile") or "").strip()
    if not value:
        return None
    path = Path(value)
    try:
        metadata = path.stat()
        if not stat.S_ISREG(metadata.st_mode) or metadata.st_uid != os.geteuid() or metadata.st_mode & 0o077:
            return None
        if metadata.st_size > MAX_OUTPUT_BYTES:
            return None
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict) or payload.get("schemaVersion") != 1:
            return None
        entries = payload.get("instances")
        if not isinstance(entries, list):
            return None
        entry = next((item for item in entries if isinstance(item, dict) and item.get("id") == instance_id), None)
        if entry is None:
            return None
        generated = _snapshot_epoch(payload.get("generatedAt"))
        max_age = max(900, state.config["pollIntervalSeconds"] * 10)
        stale = generated is None or time.time() - generated > max_age
        return entry, stale
    except Exception:
        return None


def _unavailable_cloud_runtime(config: InstanceConfig, entry: dict[str, Any], stale: bool) -> dict[str, Any]:
    observed_at = str(entry.get("observedAt") or iso_utc())
    status = str(entry.get("collectionStatus") or "unknown").lower()
    if status == "failed":
        reason = "云助手只读命令执行超时"
    elif stale:
        reason = "云助手运行态快照已陈旧"
    else:
        reason = "云助手运行态暂不可用"
    service = {
        "name": "应用服务", "entityType": "service", "instanceId": config.id,
        "instanceName": config.name, "status": "unknown", "source": "cloud_assistant",
        "collectionStatus": status, "applicationUnit": None, "activeState": "unknown",
        "subState": "unknown", "version": None, "endpointOk": None,
        "observedAt": observed_at, "stale": stale,
    }
    agent = {
        "name": "应用进程", "entityType": "process", "instanceId": config.id,
        "instanceName": config.name, "health": "unknown", "source": "cloud_assistant",
        "collectionStatus": status, "serviceUnit": None, "mainPid": None,
        "cpuPercent": None, "memoryCurrentBytes": None, "memorySharePercent": None,
        "restarts": None, "uptimeSeconds": None, "recommendation": reason,
        "recommendationReasons": [reason], "observedAt": observed_at, "history": [],
    }
    return {"service": service, "agent": agent}


def parse_cloud_assistant_runtime(
    config: InstanceConfig, entry: dict[str, Any], host_metrics: dict[str, Any], stale: bool = False,
) -> dict[str, Any]:
    if str(entry.get("collectionStatus") or "").lower() != "success":
        return _unavailable_cloud_runtime(config, entry, stale)
    text = str(entry.get("output") or "")
    if not text:
        return _unavailable_cloud_runtime(config, entry, stale)
    units: list[dict[str, Any]] = []
    processes: dict[str, dict[str, Any]] = {}
    candidates: list[dict[str, Any]] = []
    health_code: int | None = None
    for line in text.splitlines():
        fields = line.split("\t")
        if fields[0] == "APPUNIT" and len(fields) >= 3:
            properties = {}
            for field_value in fields[2:]:
                if "=" in field_value:
                    key, value = field_value.split("=", 1)
                    properties[key] = value
            units.append({"name": fields[1][:160], "properties": properties})
        elif fields[0] == "APPPROC" and len(fields) >= 8:
            processes[fields[1]] = {
                "pid": _safe_int(fields[2]), "command": fields[3][:80],
                "cpu": _safe_float(fields[4]), "memoryPercent": _safe_float(fields[5]),
                "rssBytes": (_safe_int(fields[6]) or 0) * 1024,
                "uptimeSeconds": _safe_int(fields[7]),
            }
        elif fields[0] == "CANDIDATE" and len(fields) >= 7:
            candidates.append({
                "pid": _safe_int(fields[1]), "command": fields[2][:80],
                "cpu": _safe_float(fields[3]), "memoryPercent": _safe_float(fields[4]),
                "rssBytes": (_safe_int(fields[5]) or 0) * 1024,
                "uptimeSeconds": _safe_int(fields[6]),
            })
        elif fields[0] == "HEALTH" and len(fields) >= 3 and ":3800/" in fields[1]:
            parsed = _safe_int(fields[2])
            health_code = parsed if parsed and parsed < 1000 else None

    def unit_rank(item: dict[str, Any]) -> tuple[int, str]:
        name = str(item.get("name") or "").lower()
        if name == "xiaoba-dashboard.service":
            return 0, name
        if "xiaoba" in name:
            return 1, name
        if name == "catsco-agent.service":
            return 2, name
        return 3, name

    selected = min(units, key=unit_rank) if units else None
    unit_name = str(selected.get("name")) if selected else None
    properties = selected.get("properties", {}) if selected else {}
    process = processes.get(unit_name or "") or (candidates[0] if candidates else {})
    active_state = str(properties.get("ActiveState") or ("active" if process else "unknown"))
    sub_state = str(properties.get("SubState") or ("running" if process else "unknown"))
    main_pid = _safe_int(properties.get("MainPID")) or process.get("pid")
    running = active_state == "active" and sub_state in {"running", "exited"} and (bool(main_pid) or sub_state == "exited")
    memory_current = _safe_int(properties.get("MemoryCurrent")) or process.get("rssBytes")
    memory_total = host_metrics.get("memory_total_bytes")
    memory_share = round(memory_current * 100 / memory_total, 2) if memory_current and memory_total else None
    endpoint_ok = None
    if unit_name and "xiaoba" in unit_name.lower() and health_code is not None:
        endpoint_ok = 200 <= health_code < 400
    observed_at = str(entry.get("observedAt") or iso_utc())
    service_name = unit_name.removesuffix(".service") if unit_name else (f"应用进程 {process.get('command')}" if process else "未发现 CatsCo/XiaoBa 服务")
    service_status = "healthy" if running and not stale and endpoint_ok is not False else ("warning" if running or selected else "unknown")
    process_health = "healthy" if running and main_pid and not stale else ("warning" if main_pid else "unknown")
    if stale:
        recommendation, reasons = "刷新云助手运行态快照", ["当前运行态快照已陈旧"]
    elif process_health == "healthy":
        recommendation, reasons = "运行正常", ["systemd 服务和主进程均在运行"]
    elif selected:
        recommendation, reasons = "检查应用服务状态", [f"{active_state}/{sub_state}"]
    else:
        recommendation, reasons = "确认该实例预期运行的应用", ["未发现 CatsCo/XiaoBa systemd 服务"]
    service = {
        "name": service_name, "entityType": "service", "instanceId": config.id,
        "instanceName": config.name, "status": service_status, "source": "cloud_assistant+systemd",
        "collectionStatus": "success", "applicationUnit": unit_name,
        "activeState": active_state, "subState": sub_state, "version": None,
        "endpointOk": endpoint_ok, "endpointStatusCode": health_code,
        "observedAt": observed_at, "stale": stale,
    }
    agent = {
        "name": process.get("command") or "应用进程", "entityType": "process",
        "instanceId": config.id, "instanceName": config.name, "health": process_health,
        "source": "cloud_assistant+systemd", "collectionStatus": "success",
        "serviceUnit": unit_name, "mainPid": main_pid, "cpuPercent": process.get("cpu"),
        "memoryCurrentBytes": memory_current, "memorySharePercent": memory_share,
        "restarts": _safe_int(properties.get("NRestarts")),
        "uptimeSeconds": process.get("uptimeSeconds"), "recommendation": recommendation,
        "recommendationReasons": reasons, "observedAt": observed_at, "history": [],
    }
    return {"service": service, "agent": agent}


def collect_cloud_assistant_runtime(
    state: RuntimeState, config: InstanceConfig, host_metrics: dict[str, Any],
) -> dict[str, Any]:
    loaded = _load_cloud_assistant_entry(state, config.id)
    if loaded is None:
        return {}
    entry, stale = loaded
    return parse_cloud_assistant_runtime(config, entry, host_metrics, stale)


def io_rates(state: RuntimeState, instance_id: str, observed: float, blocks: list[dict[str, Any]]) -> dict[str, float | None]:
    read_sectors = sum(item["read_sectors"] for item in blocks)
    write_sectors = sum(item["write_sectors"] for item in blocks)
    previous = state.previous_blocks.get(instance_id)
    state.previous_blocks[instance_id] = (observed, read_sectors, write_sectors)
    if not previous or observed <= previous[0]:
        return {"read_bytes_per_second": None, "write_bytes_per_second": None}
    elapsed = observed - previous[0]
    return {
        "read_bytes_per_second": round(max(0, read_sectors - previous[1]) * 512 / elapsed, 2),
        "write_bytes_per_second": round(max(0, write_sectors - previous[2]) * 512 / elapsed, 2),
    }


def classify(metrics: dict[str, Any], thresholds: dict[str, Any]) -> tuple[str, list[str]]:
    alerts: list[str] = []
    if metrics["cpu_percent"] >= float(thresholds.get("cpuPercent", 85)):
        alerts.append("CPU 持续偏高")
    if metrics["memory_used_percent"] >= float(thresholds.get("memoryPercent", 85)):
        alerts.append("内存压力偏高")
    disk_threshold = float(thresholds.get("filesystemPercent", 85))
    for filesystem in metrics["filesystems"]:
        if filesystem["used_percent"] >= disk_threshold:
            alerts.append(f"文件系统 {filesystem['mount']} 使用率偏高")
    return ("warning" if alerts else "healthy", alerts)


def collect_instance(state: RuntimeState, item: dict[str, Any]) -> None:
    config = InstanceConfig(**item)
    started = time.time()
    base = {
        "id": config.id, "name": config.name, "region": config.region,
        "regionId": config.region_id, "publicIp": config.public_ip, "source": config.source,
    }
    api_status: str | None = None
    try:
        if config.source in {"auto", "official_api"}:
            try:
                raw = collect_official(state, config)
                active_source, status = "official_api", "official_api_active"
            except OfficialApiError as error:
                api_status = error.code
                if config.source == "official_api":
                    raise
                raw = collect_guest(config)
                active_source, status = ("guest_local" if config.ssh_target == "" else "guest_ssh"), "guest_fallback_active"
        else:
            raw = collect_guest(config)
            active_source, status = config.source, "guest_fallback_active"

        observed = float(raw["observed_epoch"])
        if active_source == "official_api":
            rates = raw["disk_io"]
        else:
            rates = io_rates(state, config.id, observed, raw.pop("blocks"))
        metrics = {
            "cpu_percent": raw["cpu_percent"], "memory_used_percent": raw["memory_used_percent"],
            "memory_total_bytes": raw["memory_total_bytes"], "memory_available_bytes": raw["memory_available_bytes"],
            "load1": raw["load1"], "uptime_seconds": raw["uptime_seconds"],
            "filesystems": raw["filesystems"], "disk_io": rates,
        }
        health, alerts = classify(metrics, state.config.get("thresholds", {}))
        runtime: dict[str, Any] = {}
        if active_source == "official_api":
            runtime = collect_cloud_assistant_runtime(state, config, metrics)
        elif active_source == "guest_local":
            try:
                service, agent = collect_xiaoba_runtime(state, observed, metrics)
                service.update({"instanceId": config.id, "instanceName": config.name})
                agent.update({"instanceId": config.id, "instanceName": config.name})
                runtime = {"service": service, "agent": agent}
            except Exception:
                runtime = {
                    "service": {
                        "name": "CatsCo XiaoBa", "entityType": "service", "instanceId": config.id,
                        "instanceName": config.name, "status": "unknown", "source": "systemd+journald_aggregate",
                        "version": None, "endpointOk": False, "observedAt": iso_utc(), "stale": True,
                        "calls": parse_xiaoba_journal(""),
                    },
                    "agent": {
                        "name": "小八进程资源", "entityType": "process", "instanceId": config.id,
                        "instanceName": config.name, "health": "unknown", "recommendation": "运行数据暂不可用",
                        "recommendationReasons": ["本地运行状态采集失败"], "observedAt": iso_utc(), "history": [],
                    },
                }
        snapshot = {
            **base, "source": active_source, "status": status, "apiStatus": api_status,
            "health": health, "alerts": alerts, "hostname": raw["hostname"],
            "observedAt": iso_utc(observed), "collectedAt": iso_utc(),
            "latencyMs": round((time.time() - started) * 1000),
            "stale": time.time() - observed > max(90, state.config["pollIntervalSeconds"] * 3),
            "metrics": metrics, "error": None,
        }
        point = {
            "at": snapshot["observedAt"], "cpu": metrics["cpu_percent"],
            "memory": metrics["memory_used_percent"], "load1": metrics["load1"],
            "rootFs": next((fs["used_percent"] for fs in metrics["filesystems"] if fs["mount"] == "/"), None),
            "readBps": rates["read_bytes_per_second"], "writeBps": rates["write_bytes_per_second"],
        }
        with state.lock:
            history = state.history.setdefault(config.id, deque(maxlen=state.config["historyPoints"]))
            history.append(point)
            state.instances[config.id] = snapshot
            if runtime:
                state.xiaoba_runtime = runtime
                state.xiaoba_runtime_by_instance[config.id] = runtime
    except Exception as error:
        code = error.code if isinstance(error, OfficialApiError) else str(error)[:120]
        status = code if code in {"region_unsupported", "api_error", "no_recent_data"} else ("collector_unconfigured" if code == "collector_unconfigured" else "collector_error")
        snapshot = {
            **base, "status": status, "apiStatus": code if isinstance(error, OfficialApiError) else api_status,
            "health": "unknown", "alerts": [], "hostname": None, "observedAt": None,
            "collectedAt": iso_utc(), "latencyMs": round((time.time() - started) * 1000),
            "stale": True, "metrics": None, "error": {"code": code},
        }
        with state.lock:
            state.instances[config.id] = snapshot

def run_cycle(state: RuntimeState) -> None:
    if not state.cycle_lock.acquire(blocking=False):
        return
    try:
        workers = [threading.Thread(target=collect_instance, args=(state, item), daemon=True) for item in state.config["instances"]]
        for worker in workers:
            worker.start()
        for worker in workers:
            worker.join()
        with state.lock:
            state.last_cycle_at = iso_utc()
    finally:
        state.cycle_lock.release()


def collector_loop(state: RuntimeState) -> None:
    while state.running:
        run_cycle(state)
        deadline = time.monotonic() + state.config["pollIntervalSeconds"]
        while state.running and time.monotonic() < deadline:
            time.sleep(0.25)


def public_snapshot(state: RuntimeState) -> dict[str, Any]:
    with state.lock:
        instances = []
        for item in state.config["instances"]:
            snapshot = state.instances.get(item["id"], {
                "id": item["id"], "name": item["name"], "region": item["region"],
                "regionId": item["region_id"], "publicIp": item["public_ip"],
                "source": item.get("source", "guest_ssh"), "status": "pending",
                "health": "unknown", "alerts": [], "stale": True, "metrics": None,
                "observedAt": None, "collectedAt": None, "hostname": None, "error": None, "apiStatus": None,
            })
            runtime = state.xiaoba_runtime_by_instance.get(item["id"], {})
            instances.append({
                **snapshot,
                "history": list(state.history.get(item["id"], [])),
                "service": runtime.get("service"),
                "agent": runtime.get("agent"),
            })
        summary = {
            "total": len(instances),
            "healthy": sum(item["health"] == "healthy" and not item["stale"] for item in instances),
            "warning": sum(item["health"] == "warning" for item in instances),
            "stale": sum(bool(item["stale"]) for item in instances),
            "errors": sum(item["status"] in {"collector_error", "collector_unconfigured", "region_unsupported", "api_error", "no_recent_data"} for item in instances),
        }
        return {
            "schemaVersion": 5,
            "generatedAt": iso_utc(),
            "lastCycleAt": state.last_cycle_at,
            "pollIntervalSeconds": state.config["pollIntervalSeconds"],
            "summary": summary,
            "service": state.xiaoba_runtime.get("service"),
            "agent": state.xiaoba_runtime.get("agent"),
            "instances": instances,
        }


class DashboardHandler(SimpleHTTPRequestHandler):
    state: RuntimeState

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, directory=str(ROOT / "static"), **kwargs)

    def log_message(self, fmt: str, *args: Any) -> None:
        print(f"{self.log_date_time_string()} {self.address_string()} {fmt % args}")

    def end_headers(self) -> None:
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'")
        super().end_headers()

    def send_json(self, payload: dict[str, Any], status: int = 200) -> None:
        body = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def is_local_request(self) -> bool:
        if self.client_address[0] not in {"127.0.0.1", "::1"}:
            return False
        port = self.server.server_address[1]
        host = (self.headers.get("Host") or "").strip().lower()
        allowed = {f"127.0.0.1:{port}", f"localhost:{port}", f"[::1]:{port}"}
        allowed.update(
            value.strip().lower()
            for value in os.environ.get("CTYUN_MONITOR_ALLOWED_HOSTS", "").split(",")
            if value.strip()
        )
        return host in allowed

    def do_GET(self) -> None:
        if not self.is_local_request():
            self.send_json({"error": "forbidden"}, HTTPStatus.FORBIDDEN)
            return
        path = urlparse(self.path).path
        if path == "/api/health":
            self.send_json({"ok": True, "lastCycleAt": self.state.last_cycle_at})
            return
        if path == "/api/snapshot":
            self.send_json(public_snapshot(self.state))
            return
        if path == "/":
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self) -> None:
        if not self.is_local_request():
            self.send_json({"error": "forbidden"}, HTTPStatus.FORBIDDEN)
            return
        path = urlparse(self.path).path
        if path != "/api/refresh":
            self.send_json({"error": "not_found"}, HTTPStatus.NOT_FOUND)
            return
        threading.Thread(target=run_cycle, args=(self.state,), daemon=True).start()
        self.send_json({"accepted": True}, HTTPStatus.ACCEPTED)


def main() -> int:
    parser = argparse.ArgumentParser(description="CTYun read-only instance monitor dashboard")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=3990)
    args = parser.parse_args()
    if args.host not in {"127.0.0.1", "::1", "localhost"}:
        raise SystemExit("V1 only permits loopback binding")
    config = load_config(args.config)
    state = RuntimeState(config=config)
    state.agent_history = deque(maxlen=config["historyPoints"])
    DashboardHandler.state = state
    collector = threading.Thread(target=collector_loop, args=(state,), daemon=True)
    collector.start()
    server = ThreadingHTTPServer((args.host, args.port), DashboardHandler)
    print(f"CTYun monitor dashboard: http://{args.host}:{args.port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        state.running = False
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
