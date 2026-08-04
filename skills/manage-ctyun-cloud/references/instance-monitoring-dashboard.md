# CTYun instance monitoring dashboard

Use this runbook to assess and build a read-only instance load dashboard. Treat product and regional capability as discoverable state, not as a global constant.

## Verified official monitoring APIs

Official global monitoring endpoint:

- Base URL: `https://monitor-global.ctapi.ctyun.cn`
- Metric catalogue: `GET /v4/monitor/query-items`
- Latest metric data: `POST /v4.2/monitor/query-latest-metric-data`

The catalogue request can use `regionID`, `itemType`, `ignoreItems`, `service`, and `dimension`. Query it before requesting data so the collector does not assume that every region exposes the same service, dimension, or metric names.

The latest-data request requires the documented request body fields including:

- `regionID`
- `service`
- `dimension`
- `itemNameList`
- `dimensions`

Use EOP signing with a least-privilege read-only identity. Never log the authorization header, signing intermediates, access key, secret key, or secret storage path. Emit only safe response summaries and metrics intended for the dashboard.

## Verified capability findings from 2026-07-29

Read-only catalogue tests found an ECS monitoring service in these sampled resource pools:

- East China 1: `bb9fdb42056f11eda1610242ac110002`
- North China 2: `200000001852`
- South China 2: `200000002530`
- Southwest China 1: `200000002368`
- Southwest China 2 Guizhou: `200000002927`

The Philippines 1 resource pool `200000002769` returned a service catalogue without ECS monitoring. This means a signed request can succeed at the transport and authorization layers while the requested `ecs/ecs` capability is unsupported in that region.

These are dated observations, not permanent platform guarantees. Re-query the catalogue during onboarding and periodically afterward.

## Metrics needed for the first dashboard

The South China 2 ECS catalogue exposed 99 metrics in the read-only sample. Useful first-version metrics included:

- CPU utilization: `cpu_util`
- Memory utilization: `mem_util`
- Free memory: `free_memory`
- Used memory: `used_memory`
- Filesystem used percentage: `pused_disk_space_on`
- Filesystem used space: `used_disk_space_on`
- Filesystem free space: `free_disk_space_on`
- Filesystem total space: `total_disk_space_on`
- Disk read throughput: `disk_read_bytes_rate`
- Disk write throughput: `disk_write_bytes_rate`
- One-minute load per core: `processor_load_1_min_average_per_core`

The main observed period was 60 seconds. Use the period returned by the catalogue rather than hard-coding it.

Filesystem metrics include an instance UUID plus a `target_device` dimension representing a mount point or target device. Preserve that dimension in storage and presentation.

## Keep storage concepts separate

Do not substitute cloud-disk capacity or disk I/O for filesystem usage.

- Cloud disk capacity and I/O describe the cloud resource layer.
- Filesystem used percentage and free space describe the guest operating-system mount layer.

A useful dashboard shows both but labels them separately. An instance can have low I/O and a nearly full filesystem, or sufficient cloud volume capacity while one mount point is full.

## Capability and coverage classification

Classify each instance before declaring it monitored:

1. Region capability: does `query-items` expose the required service, dimension, and metrics?
2. Instance coverage: does the latest-data response contain current points for that instance?
3. Agent state: are guest metrics absent because an Agent is missing, unhealthy, or not supported?
4. Freshness: is the timestamp within the expected metric period plus the chosen grace interval?
5. Fallback state: is a separate guest collector available and currently reporting?

Keep these statuses distinct in the UI. `region_unsupported`, `agent_missing`, `no_recent_data`, `api_error`, and `guest_fallback_active` are operationally different states.

## Guest-side fallback

For a region without the required ECS monitoring service, use an explicitly authorized guest-side read-only collector or self-managed Agent. Collect from safe operating-system interfaces such as `/proc`, `statvfs`, and documented system counters.

A verified read-only sample from the known Philippines instance on 2026-07-29 obtained memory utilization, root-filesystem utilization, and one-minute load without changing instance configuration. That test proves the fallback path is feasible; it does not mean an Agent is installed or a production collector is running.

Installing an Agent, changing firewall rules, restarting services, or adding credentials is a write and requires explicit authorization plus rollback planning.

## Suggested dashboard architecture

Use a small collector service rather than having the browser sign cloud API calls.

1. Inventory job discovers regions and instances.
2. Capability job caches each region's metric catalogue.
3. Metric job polls latest data at the supported cadence.
4. Guest collectors push or expose only approved metrics where cloud monitoring is unavailable.
5. A normalized store retains values, dimensions, source, timestamps, and collection status.
6. The web UI reads from the normalized store and never receives cloud credentials.

For an initial implementation, poll approximately once per supported 60-second period, apply jitter, enforce request timeouts, and retain the last good point with an explicit stale flag. Do not present stale values as live.

## First-version presentation priorities

- Fleet summary: total instances, healthy, high-load, stale, unsupported, and collector-error counts.
- Per-instance status: region, source, CPU, memory, load, filesystem usage by mount, disk read/write rate, and freshness.
- Trend view: short CPU, memory, load, filesystem, and I/O histories.
- Exceptions first: memory pressure, filesystems near full, sustained CPU/load, unusual I/O, missing data, and unsupported regions.
- Source badge: official cloud monitoring or guest fallback.

Thresholds should be configurable and require persistence across several samples before alerting. A single spike should not automatically become an incident.

## Acceptance test

Before calling the dashboard operational, verify:

- one domestic ECS returns current real metric values through the latest-data API;
- memory and filesystem fields are present where expected;
- mount-point dimensions are preserved;
- the Philippines or another unsupported region is clearly marked and can report through the approved fallback;
- stale data and API failures are distinguishable;
- no secret values, authorization headers, or signing data appear in logs, browser payloads, reports, or repositories.

The 2026-07-29 work was a feasibility test. It verified catalogue coverage, API signing and read permission, required South China 2 metric names, and a Philippines guest-side sample. It did not verify account-wide Agent coverage or retrieve a real latest-data sample from an existing domestic ECS.

## Local V1 implementation

A loopback-only guest-fallback dashboard now exists at `/opt/xiaoba-cli/tools/ctyun-monitor-dashboard`. It includes a normalized snapshot API, bounded in-memory trends, CPU/memory/load/filesystem/disk-I/O presentation, freshness and source labels, fixture tests, and a browser-verified responsive page. It does not contain credentials, install an Agent, modify a cloud resource, or persist itself as a system service.

The implementation has passed local unit, API, JavaScript syntax, browser, Host-header, formatting, and static secret-pattern checks.

On 2026-07-30, the protected password secret for the known Philippines instance was found intact with mode `0600`. A new mode-`0700` askpass helper was created without copying the password into source, configuration, logs, API responses, or chat. Password-only SSH authentication succeeded with strict host-key checking and one prompt maximum. The loopback dashboard was then started on port `3990` and verified across multiple live collection cycles.

The verified live state was `guest_fallback_active`, healthy, and not stale. CPU, memory, one-minute load, root-filesystem usage, and disk read/write rates were present; bounded trend history advanced across cycles. Browser verification found one healthy instance card, four core metric cards, the filesystem row, fresh-data and guest-source labels, and no console errors. API response scanning found no password, secret, authorization, askpass, or private-key markers.

On 2026-07-30, the user authorized public exposure. The dashboard gained a `guest_local` collector so the deployed instance reads its own safe operating-system counters without carrying an SSH credential. A hardened systemd service was deployed on instance loopback `127.0.0.1:3990`, and the existing public Caddy listener on port `19990` received only a `/monitor/` route. The existing root upstream and response digest were preserved. Public browser, API, freshness, source-label, secret-marker, service, listener, configuration-permission, and rollback-backup checks passed. No security-group change was needed because TCP `19990` was already reachable.
