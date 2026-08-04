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


if __name__ == "__main__":
    unittest.main()
