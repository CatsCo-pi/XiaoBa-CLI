import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

MODULE_PATH = Path(__file__).resolve().parents[1] / "app.py"
spec = importlib.util.spec_from_file_location("ctyun_monitor_app", MODULE_PATH)
app = importlib.util.module_from_spec(spec)
assert spec.loader
sys.modules[spec.name] = app
spec.loader.exec_module(app)


class DashboardTests(unittest.TestCase):
    def test_parse_guest_output(self):
        fixture = (Path(__file__).parent / "fixture.txt").read_text()
        result = app.parse_guest_output(fixture)
        self.assertEqual(result["hostname"], "ph-web-01")
        self.assertEqual(result["cpu_percent"], 25.0)
        self.assertAlmostEqual(result["memory_used_percent"], 45.0, places=1)
        self.assertEqual(result["filesystems"][0]["mount"], "/")

    def test_secret_fields_are_rejected(self):
        with self.assertRaises(ValueError):
            app.reject_secret_fields({"instances": [], "password": "must-not-live-here"})

    def test_config_validation(self):
        payload = {
            "pollIntervalSeconds": 15,
            "historyPoints": 20,
            "instances": [{
                "id": "i-1", "name": "demo", "region": "test", "region_id": "r-1",
                "public_ip": "203.0.113.1", "ssh_target": "root@203.0.113.1", "source": "guest_ssh"
            }]
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "config.json"
            path.write_text(json.dumps(payload))
            self.assertEqual(app.load_config(path)["pollIntervalSeconds"], 15)

    def test_io_rate_uses_counter_delta(self):
        config = {"historyPoints": 20, "pollIntervalSeconds": 15, "instances": []}
        state = app.RuntimeState(config=config)
        first = app.io_rates(state, "i-1", 100, [{"read_sectors": 10, "write_sectors": 20}])
        second = app.io_rates(state, "i-1", 110, [{"read_sectors": 30, "write_sectors": 30}])
        self.assertIsNone(first["read_bytes_per_second"])
        self.assertEqual(second["read_bytes_per_second"], 1024)
        self.assertEqual(second["write_bytes_per_second"], 512)

    def test_parse_official_metrics(self):
        instance = "i-1"
        def item(name, value, unit="%", mount=None):
            dimensions = [{"name": "uuid", "value": instance}]
            if mount:
                dimensions.append({"name": "target_device", "value": mount})
            return {"itemName": name, "value": value, "itemUnit": unit,
                    "timestamp": 1000, "dimensions": dimensions}
        payload = {"returnObj": {"itemList": [
            item("cpu_util", 12.5), item("mem_util", 34.5),
            item("processor_load_1_min_average_per_core", 0.4),
            item("total_disk_space_on", 1000, "Byte", "/"),
            item("used_disk_space_on", 250, "Byte", "/"),
            item("free_disk_space_on", 750, "Byte", "/"),
            item("pused_disk_space_on", 25, "%", "/"),
            item("disk_read_bytes_rate", 2, "KB/s"),
        ]}}
        result = app.parse_official_metrics(payload, instance, now=1010)
        self.assertEqual(result["cpu_percent"], 12.5)
        self.assertEqual(result["filesystems"][0]["mount"], "/")
        self.assertEqual(result["disk_io"]["read_bytes_per_second"], 2048)

    def test_official_no_recent_data_has_fixed_code(self):
        with self.assertRaisesRegex(app.OfficialApiError, "^no_recent_data$"):
            app.parse_official_metrics({"returnObj": {"itemList": []}}, "i-1")

    def test_region_unsupported_auto_falls_back(self):
        config = {"historyPoints": 20, "pollIntervalSeconds": 15, "instances": []}
        state = app.RuntimeState(config=config)
        item = {"id": "i-1", "name": "demo", "region": "test", "region_id": "r-1",
                "public_ip": "203.0.113.1", "ssh_target": "root@203.0.113.1", "source": "auto"}
        guest = {"observed_epoch": 1000, "hostname": "host", "cpu_percent": 1,
                 "memory_used_percent": 2, "memory_total_bytes": 100,
                 "memory_available_bytes": 98, "load1": 0.1, "uptime_seconds": 10,
                 "filesystems": [], "blocks": []}
        with mock.patch.object(app, "collect_official", side_effect=app.OfficialApiError("region_unsupported")), \
             mock.patch.object(app, "collect_guest", return_value=guest), \
             mock.patch.object(app.time, "time", return_value=1001):
            app.collect_instance(state, item)
        snapshot = state.instances["i-1"]
        self.assertEqual(snapshot["status"], "guest_fallback_active")
        self.assertEqual(snapshot["apiStatus"], "region_unsupported")
        self.assertEqual(snapshot["source"], "guest_ssh")

    def test_official_collector_batches_at_ten_metrics(self):
        config = app.InstanceConfig(
            id="i-1", name="demo", region="test", region_id="r-1",
            public_ip="203.0.113.1", source="official_api",
        )
        state = app.RuntimeState(config={"pollIntervalSeconds": 60, "historyPoints": 20, "instances": []})
        calls = []

        def fake_request(path, query=None, payload=None, timeout=15):
            calls.append(payload["itemNameList"])
            return {"returnObj": {"itemList": [{
                "itemName": "cpu_util", "value": 1, "itemUnit": "%",
                "timestamp": 1000, "dimensions": [{"name": "uuid", "value": "i-1"}],
            }]}}

        with mock.patch.object(app, "region_supports_official", return_value=True), \
             mock.patch.object(app, "_official_request", side_effect=fake_request), \
             mock.patch.object(app.time, "time", return_value=1010):
            result = app.collect_official(state, config)
        self.assertEqual([len(batch) for batch in calls], [10, 1])
        self.assertEqual(result["cpu_percent"], 1)

    def test_api_exception_does_not_expose_response_or_credentials(self):
        with mock.patch.object(app, "_load_api_credentials", return_value=("AKVALUE", "SKVALUE")), \
             mock.patch.object(app.urllib.request, "urlopen", side_effect=RuntimeError("response body Authorization AKVALUE SKVALUE")):
            with self.assertRaises(app.OfficialApiError) as raised:
                app._official_request("/test")
        self.assertEqual(str(raised.exception), "api_error")
        self.assertNotIn("AKVALUE", str(raised.exception))

    def test_parse_systemd_show(self):
        result = app.parse_systemd_show(
            "ActiveState=active\nSubState=running\nMainPID=123\n"
            "MemoryCurrent=1048576\nMemoryPeak=2097152\nCPUUsageNSec=3000000000\n"
            "TasksCurrent=8\nNRestarts=2\nActiveEnterTimestamp=Fri 2026-08-07\n"
        )
        self.assertEqual(result["active_state"], "active")
        self.assertEqual(result["main_pid"], 123)
        self.assertEqual(result["memory_current_bytes"], 1048576)
        self.assertEqual(result["restarts"], 2)

    def test_parse_xiaoba_journal_aggregates_calls_without_exposing_content(self):
        journal = "\n".join([
            "[INFO] 调用AI推理",
            "[INFO] AI推理完成 耗时: 120ms",
            "[INFO] AI返回 tokens: 100+20=120",
            "[INFO] 执行工具: grep secret-user-content",
            "[WARN] API 调用失败，准备重试",
            "[ERROR] API 调用失败",
        ])
        result = app.parse_xiaoba_journal(journal)
        self.assertEqual(result["started"], 1)
        self.assertEqual(result["completed"], 1)
        self.assertEqual(result["failed"], 1)
        self.assertEqual(result["retries"], 1)
        self.assertEqual(result["inFlightEstimate"], 0)
        self.assertEqual(result["totalTokens"], 120)
        self.assertEqual(result["toolExecutions"], 1)
        self.assertNotIn("secret-user-content", json.dumps(result))

    def test_local_instance_publishes_separate_service_and_process_runtime(self):
        config = {"historyPoints": 20, "pollIntervalSeconds": 15, "instances": []}
        state = app.RuntimeState(config=config)
        state.agent_history = app.deque(maxlen=20)
        item = {
            "id": "local-1", "name": "小八主机", "region": "local", "region_id": "local",
            "public_ip": "127.0.0.1", "ssh_target": "", "source": "guest_local",
        }
        guest = {
            "observed_epoch": 1000, "hostname": "xiaoba", "cpu_percent": 10,
            "memory_used_percent": 20, "memory_total_bytes": 1000,
            "memory_available_bytes": 800, "load1": 0.2, "uptime_seconds": 10,
            "filesystems": [], "blocks": [],
        }
        service = {"name": "CatsCo XiaoBa", "status": "healthy", "endpointOk": True, "calls": {}}
        process = {"name": "小八进程资源", "health": "healthy", "history": []}
        with mock.patch.object(app, "collect_guest", return_value=guest), \
             mock.patch.object(app, "collect_xiaoba_runtime", return_value=(service, process)), \
             mock.patch.object(app.time, "time", return_value=1001):
            app.collect_instance(state, item)
        state.config["instances"] = [item]
        snapshot = app.public_snapshot(state)
        self.assertEqual(snapshot["schemaVersion"], 5)
        self.assertEqual(snapshot["service"]["entityType"] if "entityType" in snapshot["service"] else "service", "service")
        self.assertEqual(snapshot["service"]["instanceId"], "local-1")
        self.assertEqual(snapshot["agent"]["instanceName"], "小八主机")
        self.assertEqual(snapshot["instances"][0]["metrics"]["cpu_percent"], 10)
        self.assertEqual(snapshot["instances"][0]["service"]["instanceId"], "local-1")
        self.assertEqual(snapshot["instances"][0]["agent"]["instanceName"], "小八主机")

    def test_runtime_collection_failure_uses_fixed_public_message(self):
        config = {"historyPoints": 20, "pollIntervalSeconds": 15, "instances": []}
        state = app.RuntimeState(config=config)
        item = {
            "id": "local-1", "name": "小八主机", "region": "local", "region_id": "local",
            "public_ip": "127.0.0.1", "ssh_target": "", "source": "guest_local",
        }
        guest = {
            "observed_epoch": 1000, "hostname": "xiaoba", "cpu_percent": 10,
            "memory_used_percent": 20, "memory_total_bytes": 1000,
            "memory_available_bytes": 800, "load1": 0.2, "uptime_seconds": 10,
            "filesystems": [], "blocks": [],
        }
        secret = "Authorization bearer private-value"
        with mock.patch.object(app, "collect_guest", return_value=guest), \
             mock.patch.object(app, "collect_xiaoba_runtime", side_effect=RuntimeError(secret)), \
             mock.patch.object(app.time, "time", return_value=1001):
            app.collect_instance(state, item)
        public = json.dumps(state.xiaoba_runtime, ensure_ascii=False)
        self.assertNotIn(secret, public)
        self.assertIn("本地运行状态采集失败", public)

    def test_parse_cloud_assistant_runtime_success_and_timeout(self):
        config = app.InstanceConfig(
            id="i-1", name="demo", region="华南2", region_id="200000002530",
            public_ip="", source="official_api",
        )
        success = {
            "collectionStatus": "success", "observedAt": "2026-08-09T10:00:00Z",
            "output": "\n".join([
                "APPUNIT\txiaoba-dashboard.service\tMainPID=321\tNRestarts=1\tActiveState=active\tSubState=running\tMemoryCurrent=1048576",
                "APPPROC\txiaoba-dashboard.service\t321\tnode\t3.5\t1.2\t1024\t100",
                "HEALTH\thttp://127.0.0.1:3800/api/status\t200",
            ]),
        }
        runtime = app.parse_cloud_assistant_runtime(
            config, success, {"memory_total_bytes": 100 * 1024 * 1024}, False,
        )
        self.assertEqual(runtime["service"]["status"], "healthy")
        self.assertTrue(runtime["service"]["endpointOk"])
        self.assertEqual(runtime["agent"]["mainPid"], 321)
        self.assertEqual(runtime["agent"]["cpuPercent"], 3.5)
        failed = app.parse_cloud_assistant_runtime(
            config, {"collectionStatus": "failed", "observedAt": "2026-08-09T10:00:00Z", "output": ""},
            {"memory_total_bytes": 1}, False,
        )
        self.assertEqual(failed["service"]["status"], "unknown")
        self.assertEqual(failed["agent"]["collectionStatus"], "failed")
        self.assertIn("超时", failed["agent"]["recommendation"])

    def test_cloud_assistant_snapshot_requires_owner_only_permissions(self):
        payload = {
            "schemaVersion": 1, "generatedAt": app.iso_utc(),
            "instances": [{"id": "i-1", "collectionStatus": "failed", "output": ""}],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "runtime.json"
            path.write_text(json.dumps(payload))
            state = app.RuntimeState(config={
                "pollIntervalSeconds": 60, "historyPoints": 20, "instances": [],
                "cloudAssistantSnapshotFile": str(path),
            })
            path.chmod(0o644)
            self.assertIsNone(app._load_cloud_assistant_entry(state, "i-1"))
            path.chmod(0o600)
            self.assertIsNotNone(app._load_cloud_assistant_entry(state, "i-1"))

    def test_official_instance_merges_cloud_assistant_runtime(self):
        item = {
            "id": "i-1", "name": "demo", "region": "华南2", "region_id": "200000002530",
            "public_ip": "", "ssh_target": "", "source": "official_api",
        }
        state = app.RuntimeState(config={"historyPoints": 20, "pollIntervalSeconds": 60, "instances": [item]})
        official = {
            "observed_epoch": 1000, "hostname": "demo", "cpu_percent": 1,
            "memory_used_percent": 2, "memory_total_bytes": 1000,
            "memory_available_bytes": 980, "load1": 0.1, "uptime_seconds": 10,
            "filesystems": [], "disk_io": {"read_bytes_per_second": 0, "write_bytes_per_second": 0},
        }
        runtime = {
            "service": {"name": "catsco-agent", "status": "healthy", "collectionStatus": "success"},
            "agent": {"name": "node", "health": "healthy", "collectionStatus": "success"},
        }
        with mock.patch.object(app, "collect_official", return_value=official), \
             mock.patch.object(app, "collect_cloud_assistant_runtime", return_value=runtime), \
             mock.patch.object(app.time, "time", return_value=1001):
            app.collect_instance(state, item)
        snapshot = app.public_snapshot(state)
        self.assertEqual(snapshot["instances"][0]["service"]["name"], "catsco-agent")
        self.assertEqual(snapshot["instances"][0]["agent"]["name"], "node")
        self.assertEqual(snapshot["instances"][0]["source"], "official_api")


if __name__ == "__main__":
    unittest.main()
