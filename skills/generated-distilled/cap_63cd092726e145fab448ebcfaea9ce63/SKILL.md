---
name: "assess-ctyun-instance-monitoring-feasibility"
description: "Assess feasibility of a read-only CTYun (天翼云) instance load dashboard: verify official monitoring API catalogue coverage per region, confirm memory and filesystem metric support, plan a guest-side read-only fallback for unsupported regions, document findings in a runbook, and deliver a feasibility PDF report."
user-invocable: true
x-xiaoba-capability-handle: "cap_63cd092726e145fab448ebcfaea9ce63"
x-xiaoba-transition-id: "transition-90c965f6-04ff-49a6-9d29-484c53cb319f"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-14:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-14:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:15:6297f7a9:settlement-2026-07-29T19:02:58.110Z"
---

# Assess CTYun Instance Monitoring Feasibility

Assess whether a read-only CTYun (天翼云) instance load dashboard is feasible for the requested regions and metrics by verifying official monitoring API coverage, and plan a guest-side read-only fallback for unsupported regions. Deliver the findings as a feasibility PDF report and a runbook reference.

## When to use
Use when the user asks to continue or perform a feasibility assessment of a CTYun instance load/monitoring dashboard, including memory and filesystem (disk) metrics and questions of regional API support (e.g., domestic regions vs. Philippines).

## Inputs required
- Target regions / resource pools to assess. Treat regional capability as discoverable state, not a global constant — re-query the catalogue each run.
- Metrics in scope (the 2026-07-29 evidence covers memory and filesystem/disk usage; CPU/load may be added per request).
- Explicit current authorization for read-only API access. Do not inherit credentials or permissions from any prior session.

## Steps
1. Confirm the assessment is read-only. Do not modify cloud resources, and do not claim "no resources modified" without direct verification.
2. Use EOP signing with a least-privilege read-only identity. Never log the authorization header, signing intermediates, access key, secret key, or secret storage path; emit only safe response summaries and metrics intended for the dashboard.
3. For each region, query the metric catalogue before requesting any data:
   - Base URL: `https://monitor-global.ctapi.ctyun.cn`
   - `GET /v4/monitor/query-items` with `regionID`, `itemType`, `ignoreItems`, `service`, `dimension`
   - Record whether an ECS monitoring service exists for that resource pool. Verified as of 2026-07-29 in East China 1, North China 2, South China 2, Southwest China 1, and Southwest China 2 Guizhou. The Philippines 1 pool returned a catalogue without ECS monitoring, so it requires a guest-side read-only collection fallback.
4. Where the service exists, fetch latest metric data with `POST /v4.2/monitor/query-latest-metric-data` using the documented body fields: `regionID`, `service`, `dimension`, `itemNameList`, `dimensions`.
5. Document the findings in a runbook reference (for example under a cloud-management skill's references) covering verified endpoints, per-region coverage, the guest fallback for unsupported regions, presentation priorities, configurable thresholds with persistence before alerting, and an acceptance test.
6. Deliver the feasibility PDF report to the user (send_file with the PDF path and a user-facing file name).

## Boundaries
- This is a feasibility assessment only. The 2026-07-29 evidence verified catalogue coverage, API signing and read permission, required South China 2 metric names, and a Philippines guest-side sample. It did NOT verify account-wide Agent coverage or retrieve a real latest-data sample from an existing domestic ECS; those remain acceptance-test items.
- Re-verify catalogue coverage per run; regional service availability is discoverable state and must not be assumed constant.
- Do not create, modify, or delete cloud resources as part of this assessment, and never disclose or log credentials, signing intermediates, or secret storage paths.
