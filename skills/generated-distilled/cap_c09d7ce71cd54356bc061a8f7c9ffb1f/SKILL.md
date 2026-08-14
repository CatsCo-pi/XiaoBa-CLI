---
name: "tianyi-cloud-instance-monitoring-dashboard"
description: "Plan a real-time monitoring dashboard for Tianyi Cloud instance load via OpenAPI: feasibility answer, scheduled backend collection with real-time web refresh, OpenCLI fallback, first-version scope (overall health/load, single-machine trends, anomaly alerts), monitoring-plugin caveat for memory/disk, read-only prototype, and region coverage confirmation before later cost/events/operation iterations."
user-invocable: true
x-xiaoba-capability-handle: "cap_c09d7ce71cd54356bc061a8f7c9ffb1f"
x-xiaoba-transition-id: "transition-e092c335-2cbb-4495-ad83-3db8e0657534"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-13:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:13:1413fbc9:settlement-2026-07-29T18:34:18.074Z"
---

# Tianyi Cloud Instance Monitoring Dashboard (Feasibility & First-Version Scope)

## When to use
Use this guidance when the user asks whether it is feasible to build a real-time monitoring dashboard for cloud instance load via an API, and what key information it should show, intending to refine it gradually. The evidence covers exactly this question for Tianyi Cloud (天翼云) instances.

Do not apply while the user is correcting or iterating on the same task, and do not extend the guidance beyond Tianyi Cloud OpenAPI-based monitoring dashboard planning.

## Guidance
1. Feasibility answer: yes — pull the instance list and monitoring metrics through the Tianyi Cloud OpenAPI, collect them on a schedule in a backend, and refresh a web dashboard in real time. Keep OpenCLI only as a fallback path.
2. Scope the first version to three blocks:
   - Overall health and load
   - Per-instance (single-machine) trends
   - Anomaly alerts
3. Call out that memory and disk metrics may depend on a monitoring plugin; do not assume they are available out of the box.
4. Start with a read-only prototype, and confirm that the target region's (e.g., South China / 华南区) API coverage exists before expanding scope.
5. Plan to add cost, events, and an operation entry only in later iterations, after the read-only baseline is confirmed.

## Boundaries
- This is a one-turn feasibility proposal, not a validated implementation. It does not evidence actual API access, credentials, permissions, or regional API coverage.
- Require explicit current authorization and an available login state before any API call; do not inherit access or permissions from this episode.
- Confirm region coverage and monitoring-plugin availability before committing to memory/disk or cost/events/operation features.
