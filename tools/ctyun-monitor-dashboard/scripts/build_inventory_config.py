#!/usr/bin/env python3
"""Build a CTYun dashboard configuration from a read-only console inventory export.

This script only transforms an already obtained inventory JSON. It never calls a
cloud API, reads credentials, opens SSH connections, or changes cloud resources.
The generated instances use official_api mode, so unsupported regions and absent
monitoring data stay explicitly visible in the dashboard instead of attempting
an unauthorised guest fallback.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

ECS_PRODUCT_ID = "10000000"
REGION_LABELS = {
    "cn-gdgz1": "广州4",
    "200000002530": "华南2",
    "200000002769": "菲律宾1",
}


def require_string(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"missing {field}")
    return value.strip()


def extract_instances(inventory: Any) -> list[dict[str, str]]:
    if not isinstance(inventory, list):
        raise ValueError("inventory root must be a list")
    instances: list[dict[str, str]] = []
    seen: set[str] = set()
    for group in inventory:
        if not isinstance(group, dict):
            continue
        query = group.get("q") or {}
        if not isinstance(query, dict) or str(query.get("prodId")) != ECS_PRODUCT_ID:
            continue
        region_id = require_string(query.get("regionId"), "q.regionId")
        for item in group.get("items") or []:
            if not isinstance(item, dict):
                continue
            # orgResourceId is the observed console inventory anchor. Operators may
            # replace it with a verified monitoring UUID if the two differ.
            instance_id = require_string(item.get("orgResourceId"), "item.orgResourceId")
            if instance_id in seen:
                continue
            seen.add(instance_id)
            raw_name = str(item.get("resourceName") or "").strip()
            name = raw_name if raw_name and raw_name != "-" else instance_id
            region = str(item.get("regionName") or REGION_LABELS.get(region_id) or region_id).strip()
            instances.append({
                "id": instance_id,
                "name": name[:128],
                "region": region[:128],
                "region_id": region_id,
                "public_ip": "",
                "source": "official_api",
            })
    return sorted(instances, key=lambda value: (value["region_id"], value["name"].casefold(), value["id"]))


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a credential-free CTYun dashboard config from a console inventory export")
    parser.add_argument("inventory", type=Path, help="read-only console inventory JSON")
    parser.add_argument("--output", type=Path, required=True, help="new dashboard config path")
    parser.add_argument("--interval", type=int, default=60)
    parser.add_argument("--history", type=int, default=120)
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit("refusing to overwrite an existing output file")
    if not 5 <= args.interval <= 300:
        raise SystemExit("--interval must be between 5 and 300")
    if not 10 <= args.history <= 1440:
        raise SystemExit("--history must be between 10 and 1440")
    inventory = json.loads(args.inventory.read_text(encoding="utf-8"))
    instances = extract_instances(inventory)
    if not instances:
        raise SystemExit("no ECS instances found in inventory")
    payload = {
        "pollIntervalSeconds": args.interval,
        "historyPoints": args.history,
        "thresholds": {"cpuPercent": 85, "memoryPercent": 85, "filesystemPercent": 85},
        "instances": instances,
    }
    fd = os.open(args.output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        json.dump(payload, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    regions = ", ".join(sorted({item["region"] for item in instances}))
    print(f"created {args.output} with {len(instances)} ECS instances across {regions}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
