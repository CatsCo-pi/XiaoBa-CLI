---
name: "verify-tiangyi-cloud-openapi-coverage"
description: "Verify and explain what Tiangyi Cloud (天翼云) official OpenAPI can and cannot cover for ECS instance state and monitoring: control-plane query limits, monitoring data-plane endpoints (query-items, query-latest-metric-data), in-instance agent dependencies, explicit API limitations, and evidence boundaries."
user-invocable: true
x-xiaoba-capability-handle: "cap_14cb76744f24465ca2dc1323b4d39880"
x-xiaoba-transition-id: "transition-07ba3cde-8f88-44de-bdd3-f5579c1fc0c5"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#episode-episode:6:cf5402dc:settlement-2026-07-31T06:11:45.047Z"
---

# Verify Tiangyi Cloud OpenAPI Coverage

## When to use
Use this skill when asked to verify or explain what Tiangyi Cloud (天翼云) official OpenAPI can and cannot cover for an ECS instance state/monitoring scenario — for example, whether control-plane query APIs can prove instance health, which monitoring endpoints exist, and what data depends on an in-instance agent. It is bounded to Tiangyi Cloud official OpenAPI coverage verification; do not extend it to other clouds, arbitrary articles, or undocumented claims.

## Inputs required
- Region ID and ECS instance UUID for any concrete metric lookup.
- Access to Tiangyi Cloud official documentation or a verified site cache (OpenAPI center, help docs).
- For any actual API call: AK/SK signature and matching IAM permissions must be confirmed as currently available and authorized; never reuse credentials or access from prior sessions.

## Verification framework
Structure the conclusion along three distinct layers; do not conflate them.

1. Resource control plane — ECS query APIs return cloud-side state only: instance lifecycle, running/power state, and resource attributes such as flavor, network, and disk. These cannot prove operating system, application, or port health.
2. Monitoring data plane — Cloud monitoring provides a metric catalog and a latest-metric-value endpoint:
   - `https://monitor-global.ctapi.ctyun.cn/v4/monitor/query-items` — discover the metricName, unit, and period actually opened for a given regionID with service=ecs, dimension=ecs.
   - `https://monitor-global.ctapi.ctyun.cn/v4.2/monitor/query-latest-metric-data` — return the most recent monitoring points by instance UUID and itemNameList.
   - Do not hard-code the set of available metrics; treat query-items output as authoritative for what is actually open.
3. Instance internal state — processes, systemd services, port listening, logs, filesystem details, and application health are not ECS control-plane state. Some memory and disk-partition metrics depend on an in-instance monitoring Agent; without the agent installed and authorized, open APIs cannot produce them.

## Limitations to state explicitly
- Requires AK/SK signature and matching IAM permissions.
- The correct region must be specified; mismatched resource UUID, region, or metric name returns no data.
- "Latest" values are the most recently reported monitoring points, not real-time probes; collection and aggregation delays are possible.
- The latest endpoint does not provide full history; historical trends require a separate historical monitoring query API and are subject to period, time range, retention, and per-query count limits.
- Metric scope varies by region, resource type, and Agent status; call query-items first.
- Cloud platform running state, monitoring metrics, and instance internal health are not interchangeable.

## Evidence boundary
Cite only official entry points confirmed in the available evidence:
- Tiangyi Cloud OpenAPI center: https://www.ctyun.cn/document/api
- Tiangyi Cloud help docs: https://www.ctyun.cn/document
- The two ctapi monitoring endpoints listed above.

Do not fabricate deeper documentation links (bookId/pageId) or unverified fixed time windows and retention days.

## Output
Deliver a verification conclusion organized by the three layers, followed by the explicit limitations and the evidence boundary.
