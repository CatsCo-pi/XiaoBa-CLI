# CTYun OpenAPI coverage and limits

## Answer to “can API obtain all status data?”

No single CTYun API returns every kind of state. Use three layers and do not substitute one for another.

1. Resource control plane. Official product APIs can return lifecycle or power state and resource attributes such as instance identity, flavor, network, disk, EIP, VPC, security-group attachment, and security-group rules when the IAM identity has the matching product and region permissions.
2. Monitoring data plane. Cloud Monitoring exposes the metrics actually available in a region and the latest reported values. Metric availability varies by region, resource type, and monitoring-Agent state.
3. Guest and application plane. Processes, systemd services, listening sockets, host firewall, container mappings, logs, files, and application health require Cloud Assistant or authorized SSH/guest collection. OpenAPI control-plane state cannot prove that a public service is healthy.

## Verified official entry points

Official API catalogue: https://www.ctyun.cn/document/api
Official help centre: https://www.ctyun.cn/document

Verified monitoring operations:

- GET https://monitor-global.ctapi.ctyun.cn/v4/monitor/query-items
- POST https://monitor-global.ctapi.ctyun.cn/v4.2/monitor/query-latest-metric-data

Verified read-only VPC operations observed in this environment:

- GET https://ctvpc-global.ctapi.ctyun.cn/v4/vpc/describe-security-group-attribute
- GET https://ctvpc-global.ctapi.ctyun.cn/v4/vpc/describe-security-group-rules

Do not derive write operations from these names. Confirm every write endpoint and schema in the current official API catalogue before use.

## Region and query rules

- Preserve the product's region identifier exactly. This account has both symbolic identifiers such as cn-gdgz1 and numeric identifiers such as 200000002769. Do not translate or normalize them without official evidence.
- Inventory usually requires per-product and per-region pagination. “All resources” means enumerating every authorized product, region, project, and page, then joining IDs; it is not one request.
- IAM determines visibility. A successful empty response can mean no resources, wrong region, wrong identifier, unsupported metric, missing Agent, or insufficient scope.
- Monitoring latest values are recently reported points, not synchronous health probes. Historical series require a separately verified history operation and are subject to API-specific time range, period, retention, and page limits.

## Credential policy

- Keep access_key and secret_key only in an approved mode-0600 secret file owned by the runtime user.
- The Skill stores workflow and non-secret resource anchors, never secret values.
- scripts/ctyun_openapi.py resolves the existing protected pointer by default, rejects group/world-readable credential files, signs in memory, and never prints Authorization headers or signing intermediates.
- Full API responses are written only when --output is explicitly supplied; the client creates a new mode-0600 file and refuses to overwrite an existing file.
- Key creation, rotation, deletion, and IAM scope expansion remain explicit changes requiring authorization.

## Current allowlisted client operations

- monitor-items
- monitor-latest
- security-group-attribute
- security-group-rules

The allowlist is intentionally narrow. Add an operation only after its official method, endpoint, parameters, permissions, pagination, response schema, and read/write impact have been verified.
