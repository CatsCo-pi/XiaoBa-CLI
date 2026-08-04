#!/usr/bin/env python3
"""Safe, allowlisted CTYun OpenAPI client.

Credentials are loaded from a protected JSON file containing access_key and
secret_key. Secret values and authorization headers are never printed.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import hmac
import json
import os
from pathlib import Path
import ssl
import stat
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

DEFAULT_POINTER = Path("/opt/xiaoba-cli/tmp/ctyun-credential-pointer")

OPERATIONS = {
    "monitor-items": {
        "method": "GET",
        "origin": "https://monitor-global.ctapi.ctyun.cn",
        "path": "/v4/monitor/query-items",
        "required": ("regionID",),
        "defaults": {"itemType": "series", "ignoreItems": "false", "service": "ecs", "dimension": "ecs"},
    },
    "monitor-latest": {
        "method": "POST",
        "origin": "https://monitor-global.ctapi.ctyun.cn",
        "path": "/v4.2/monitor/query-latest-metric-data",
        "required": ("regionID", "instance", "metrics"),
    },
    "security-group-attribute": {
        "method": "GET",
        "origin": "https://ctvpc-global.ctapi.ctyun.cn",
        "path": "/v4/vpc/describe-security-group-attribute",
        "required": ("regionID", "securityGroupID"),
        "defaults": {"direction": "all"},
    },
    "security-group-rules": {
        "method": "GET",
        "origin": "https://ctvpc-global.ctapi.ctyun.cn",
        "path": "/v4/vpc/describe-security-group-rules",
        "required": ("regionID",),
        "defaults": {"pageNo": "1", "pageSize": "100"},
    },
}

SENSITIVE_NAMES = {
    "access_key", "secret_key", "password", "authorization", "eop-authorization",
    "cookie", "set-cookie", "token", "private_key", "privatekey",
}


def _mac(key: bytes | str, value: bytes | str) -> bytes:
    if isinstance(key, str):
        key = key.encode("utf-8")
    if isinstance(value, str):
        value = value.encode("utf-8")
    return hmac.new(key, value, hashlib.sha256).digest()


def canonical_query(params: dict[str, str]) -> str:
    # Match the CTYun EOP canonical form: sorted keys, percent-encoded values.
    return urllib.parse.urlencode(sorted(params.items()), doseq=False, safe="")


def sign_request(ak: str, sk: str, query: dict[str, str], body: bytes,
                 eop_date: str | None = None, request_id: str | None = None) -> dict[str, str]:
    eop_date = eop_date or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    request_id = request_id or str(uuid.uuid4())
    query_string = canonical_query(query)
    digest = hashlib.sha256(body).hexdigest()
    header_string = f"ctyun-eop-request-id:{request_id}\neop-date:{eop_date}\n"
    signature_string = f"{header_string}\n{query_string}\n{digest}"
    sign_date = eop_date.split("T", 1)[0]
    key = _mac(_mac(_mac(sk, eop_date), ak), sign_date)
    signature = base64.b64encode(_mac(key, signature_string)).decode("ascii")
    return {
        "ctyun-eop-request-id": request_id,
        "eop-date": eop_date,
        "Eop-Authorization": f"{ak} Headers=ctyun-eop-request-id;eop-date Signature={signature}",
        "Content-Type": "application/json",
        "User-Agent": "catsco-ctyun-openapi-readonly/1",
    }


def _assert_private_regular_file(path: Path, label: str) -> None:
    st = path.lstat()
    if not stat.S_ISREG(st.st_mode):
        raise ValueError(f"{label} is not a regular file")
    if st.st_uid != os.geteuid():
        raise PermissionError(f"{label} is not owned by the current user")
    if stat.S_IMODE(st.st_mode) & 0o077:
        raise PermissionError(f"{label} permissions must not grant group/other access")


def resolve_credentials(explicit: str | None, pointer: Path = DEFAULT_POINTER) -> Path:
    if explicit:
        path = Path(explicit).expanduser()
    else:
        _assert_private_regular_file(pointer, "credential pointer")
        raw = pointer.read_text(encoding="utf-8").strip()
        path = Path(raw)
        if not path.is_absolute():
            raise ValueError("credential pointer must contain an absolute path")
    _assert_private_regular_file(path, "credential file")
    return path


def load_credentials(path: Path) -> tuple[str, str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    ak, sk = data.get("access_key"), data.get("secret_key")
    if not isinstance(ak, str) or not ak or not isinstance(sk, str) or not sk:
        raise ValueError("credential file must contain non-empty access_key and secret_key")
    return ak, sk


def safe_object(value):
    if isinstance(value, dict):
        return {k: ("[REDACTED]" if k.lower() in SENSITIVE_NAMES else safe_object(v)) for k, v in value.items()}
    if isinstance(value, list):
        return [safe_object(v) for v in value]
    return value


def response_summary(obj, http_status: int, byte_count: int) -> dict:
    result = {"http_status": http_status, "bytes": byte_count}
    if isinstance(obj, dict):
        for key in ("statusCode", "errorCode", "message", "msgDesc"):
            if key in obj:
                result[key] = safe_object(obj[key])
        result["top_keys"] = sorted(obj.keys())
        return_obj = obj.get("returnObj")
        result["returnObj_type"] = type(return_obj).__name__
        if isinstance(return_obj, dict):
            result["returnObj_keys"] = sorted(return_obj.keys())
    else:
        result["json_type"] = type(obj).__name__
    return result


def api_succeeded(obj, http_status: int) -> bool:
    if not 200 <= http_status < 300:
        return False
    if not isinstance(obj, dict):
        return True
    status_code = obj.get("statusCode")
    if status_code is not None and status_code not in (0, 800, "0", "800", "SUCCESS", "success"):
        return False
    error_code = obj.get("errorCode")
    if error_code not in (None, "") and str(error_code).upper() not in ("0", "SUCCESS"):
        return False
    return True


def build_parameters(args, spec):
    supplied = {}
    for item in args.param:
        if "=" not in item:
            raise ValueError(f"invalid --param {item!r}; expected KEY=VALUE")
        key, value = item.split("=", 1)
        if not key:
            raise ValueError("parameter key must not be empty")
        supplied[key] = value
    supplied.update({k: v for k, v in vars(args).items() if k in ("regionID", "securityGroupID", "direction", "pageNo", "pageSize") and v is not None})
    for key, value in spec.get("defaults", {}).items():
        supplied.setdefault(key, value)
    missing = [key for key in spec["required"] if key not in supplied and getattr(args, key, None) in (None, [])]
    if missing:
        raise ValueError("missing required argument(s): " + ", ".join(missing))
    return supplied


def prepare_request(args):
    spec = OPERATIONS[args.operation]
    params = build_parameters(args, spec)
    if args.operation == "monitor-latest":
        body_obj = {
            "regionID": args.regionID,
            "service": "ecs",
            "dimension": "ecs",
            "itemNameList": args.metrics,
            "dimensions": [{"name": "uuid", "value": [args.instance]}],
        }
        body = json.dumps(body_obj, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        query = {}
    else:
        body = b""
        query = {k: str(v) for k, v in params.items()}
    return spec, query, body


def main() -> int:
    parser = argparse.ArgumentParser(description="Allowlisted read-only CTYun OpenAPI client")
    parser.add_argument("operation", choices=sorted(OPERATIONS))
    parser.add_argument("--credentials", help="protected credential JSON; defaults to protected pointer")
    parser.add_argument("--region", dest="regionID")
    parser.add_argument("--instance")
    parser.add_argument("--metric", dest="metrics", action="append", default=[])
    parser.add_argument("--security-group", dest="securityGroupID")
    parser.add_argument("--direction", choices=("ingress", "egress", "all"))
    parser.add_argument("--page", dest="pageNo")
    parser.add_argument("--page-size", dest="pageSize")
    parser.add_argument("--param", action="append", default=[], metavar="KEY=VALUE",
                        help="additional documented query parameter")
    parser.add_argument("--output", help="write full redacted JSON response to a mode-0600 file")
    parser.add_argument("--timeout", type=float, default=25.0)
    args = parser.parse_args()

    try:
        cred_path = resolve_credentials(args.credentials)
        ak, sk = load_credentials(cred_path)
        spec, query, body = prepare_request(args)
        headers = sign_request(ak, sk, query, body)
        url = spec["origin"] + spec["path"]
        if query:
            url += "?" + canonical_query(query)
        request = urllib.request.Request(url, data=(body if spec["method"] == "POST" else None), headers=headers, method=spec["method"])
        try:
            with urllib.request.urlopen(request, timeout=args.timeout, context=ssl.create_default_context()) as response:
                raw, status_code = response.read(), response.status
        except urllib.error.HTTPError as exc:
            raw, status_code = exc.read(), exc.code
        try:
            obj = json.loads(raw)
        except Exception:
            print(json.dumps({"http_status": status_code, "bytes": len(raw), "json": False,
                              "body_sha256": hashlib.sha256(raw).hexdigest()}))
            return 3
        if args.output:
            output = Path(args.output).expanduser()
            if output.exists():
                raise FileExistsError("refusing to overwrite existing output file")
            fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(safe_object(obj), stream, ensure_ascii=False, indent=2)
                stream.write("\n")
        print(json.dumps(response_summary(obj, status_code, len(raw)), ensure_ascii=False, sort_keys=True))
        return 0 if api_succeeded(obj, status_code) else 2
    except Exception as exc:
        print(json.dumps({"error": type(exc).__name__, "message": str(exc)[:240]}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
