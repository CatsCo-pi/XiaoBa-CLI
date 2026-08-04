#!/usr/bin/env python3
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).with_name("ctyun_openapi.py")
spec = importlib.util.spec_from_file_location("ctyun_openapi", MODULE)
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


class CTYunOpenAPITests(unittest.TestCase):
    def test_query_is_stable_and_encoded(self):
        self.assertEqual(api.canonical_query({"z": "a b", "a": "x/y"}), "a=x%2Fy&z=a+b")

    def test_signature_is_deterministic_and_authorization_not_summarized(self):
        headers = api.sign_request("example-ak", "example-sk", {"b": "2", "a": "1"}, b"{}",
                                   "20260731T010203Z", "00000000-0000-0000-0000-000000000000")
        self.assertEqual(headers["eop-date"], "20260731T010203Z")
        self.assertEqual(headers["ctyun-eop-request-id"], "00000000-0000-0000-0000-000000000000")
        self.assertIn("Signature=", headers["Eop-Authorization"])
        summary = api.response_summary({"statusCode": 800, "returnObj": {"data": []}}, 200, 42)
        self.assertNotIn("Eop-Authorization", json.dumps(summary))
        self.assertNotIn("example-ak", json.dumps(summary))

    def test_api_success_checks_business_status(self):
        self.assertTrue(api.api_succeeded({"statusCode": 800, "errorCode": "SUCCESS"}, 200))
        self.assertFalse(api.api_succeeded({"statusCode": 900, "errorCode": "Monitor.DataQuery.AccessFailed"}, 200))
        self.assertFalse(api.api_succeeded({"statusCode": 800, "errorCode": "SUCCESS"}, 500))

    def test_sensitive_response_keys_are_redacted(self):
        obj = api.safe_object({"token": "x", "nested": {"Authorization": "y", "ok": 1}})
        self.assertEqual(obj["token"], "[REDACTED]")
        self.assertEqual(obj["nested"]["Authorization"], "[REDACTED]")
        self.assertEqual(obj["nested"]["ok"], 1)

    def test_credentials_require_private_mode(self):
        with tempfile.TemporaryDirectory() as temp:
            cred = Path(temp) / "cred.json"
            cred.write_text('{"access_key":"a","secret_key":"s"}')
            os.chmod(cred, 0o644)
            with self.assertRaises(PermissionError):
                api.resolve_credentials(str(cred))
            os.chmod(cred, 0o600)
            self.assertEqual(api.resolve_credentials(str(cred)), cred)

    def test_monitor_latest_body(self):
        class Args:
            operation = "monitor-latest"
            regionID = "cn-gdgz1"
            instance = "instance-id"
            metrics = ["cpu_util"]
            param = []
            securityGroupID = direction = pageNo = pageSize = None
        spec, query, body = api.prepare_request(Args())
        self.assertEqual(spec["method"], "POST")
        self.assertEqual(query, {})
        parsed = json.loads(body)
        self.assertEqual(parsed["dimensions"][0]["value"], ["instance-id"])


if __name__ == "__main__":
    unittest.main()
