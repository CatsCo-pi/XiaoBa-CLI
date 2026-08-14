import importlib.util
import json
import sys
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "build_inventory_config.py"
spec = importlib.util.spec_from_file_location("ctyun_monitor_inventory", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
assert spec.loader
sys.modules[spec.name] = module
spec.loader.exec_module(module)


class InventoryConfigTests(unittest.TestCase):
    def test_extracts_ecs_only_and_uses_readonly_official_source(self):
        inventory = [
            {"q": {"prodId": "10010020", "regionId": "r-1"}, "items": [{"orgResourceId": "eip-1"}]},
            {"q": {"prodId": "10000000", "regionId": "r-1"}, "items": [
                {"orgResourceId": "vm-2", "resourceName": "-", "regionName": "测试区"},
                {"orgResourceId": "vm-1", "resourceName": "Worker", "regionName": "测试区"},
                {"orgResourceId": "vm-1", "resourceName": "Worker duplicate", "regionName": "测试区"},
            ]},
        ]
        result = module.extract_instances(inventory)
        self.assertEqual([item["id"] for item in result], ["vm-2", "vm-1"])
        self.assertEqual(result[0]["name"], "vm-2")
        self.assertEqual(result[1]["source"], "official_api")
        self.assertEqual(result[1]["public_ip"], "")

    def test_rejects_non_list_inventory(self):
        with self.assertRaisesRegex(ValueError, "root"):
            module.extract_instances({"groups": []})


if __name__ == "__main__":
    unittest.main()
