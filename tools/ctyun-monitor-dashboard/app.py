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
            instances.append({**snapshot, "history": list(state.history.get(item["id"], []))})
        summary = {
            "total": len(instances),
            "healthy": sum(item["health"] == "healthy" and not item["stale"] for item in instances),
            "warning": sum(item["health"] == "warning" for item in instances),
            "stale": sum(bool(item["stale"]) for item in instances),
            "errors": sum(item["status"] in {"collector_error", "collector_unconfigured", "region_unsupported", "api_error", "no_recent_data"} for item in instances),
        }
        return {
            "schemaVersion": 1,
            "generatedAt": iso_utc(),
            "lastCycleAt": state.last_cycle_at,
            "pollIntervalSeconds": state.config["pollIntervalSeconds"],
            "summary": summary,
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
