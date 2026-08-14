---
name: "ecs-dashboard-data-sources"
description: "Explain which ECS server dashboard data (instance status, specs, network, disk, CPU/memory/load metrics) is available via the Alibaba Cloud ECS API, versus full server logs requiring a monitoring/log Agent and log service, versus process/port/application health requiring Cloud Assistant or SSH."
user-invocable: true
x-xiaoba-capability-handle: "cap_a980fc524e384dd6abb2fe073c47b7b1"
x-xiaoba-transition-id: "transition-d287a146-a25f-4e43-b6ad-848546e83844"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1085.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1085.jsonl#episode-episode:1:f670aecd:settlement-2026-08-03T02:44:21.395Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1085.jsonl#turn-1:user-intent"
---

# ECS Dashboard Data Sources via API vs Agent/SSH

## Trigger
Apply when the user asks whether Alibaba Cloud ECS (Elastic Compute Service) API can supply the data needed for a server dashboard or monitoring view — e.g., instance status, specifications, network, disk, and CPU/memory/load metrics — and whether full logs or process-level health are included.

## Guidance
Answer by separating what the ECS API natively provides from what requires additional components:

1. **Available directly through the ECS API**: instance status, instance specifications, network, disk, and monitoring metrics such as CPU, memory, and load.
2. **Not native to the ECS API**: "full server logs". Obtaining complete server logs requires installing a monitoring/log Agent and integrating it with a cloud monitoring or log service (e.g., Cloud Monitoring / Log Service).
3. **Still requires Cloud Assistant or SSH**: process-level checks, port status, and application health — these are not covered by the ECS API or the monitoring metrics above.

## Boundaries
- This skill covers explaining Alibaba Cloud ECS API data availability boundaries only. Do not extend the claims to other cloud providers or to arbitrary server/dashboard scenarios.
- It answers a capability question; it does not grant or assume any account access, credentials, permissions, or ability to call the ECS API. Do not perform live account operations based on this skill.
- Keep the answer scoped to the distinction between API-native data, agent/log-service data, and Cloud Assistant/SSH data. Do not overgeneralize to other API capabilities or services not mentioned in the evidence.
- Do not reuse this pattern while the user is correcting or iterating on the task.

## Verification
- Confirm the answer distinguishes (a) data available via ECS API, (b) full server logs requiring a monitoring/log Agent plus a log service, and (c) process/port/application health requiring Cloud Assistant or SSH.
- Do not claim the ECS API returns complete server logs or process/application health without an Agent or Cloud Assistant/SSH.
