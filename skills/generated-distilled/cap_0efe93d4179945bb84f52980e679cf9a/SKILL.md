---
name: "check-tianyi-cloud-monitoring-availability"
description: "Clarify availability of a Tianyi Cloud (天翼云) server status monitoring platform: based on the current task's information, indicate that a Tianyi Cloud operations management capability is understood to be present but no independent monitoring platform is evidenced, and offer to inspect instances, ports, security groups, and available monitoring interfaces."
user-invocable: true
x-xiaoba-capability-handle: "cap_0efe93d4179945bb84f52980e679cf9a"
x-xiaoba-transition-id: "transition-4d226776-e3fd-4fef-9c6b-61e7c6a6e35e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#episode-episode:1:e2370b6f:settlement-2026-08-04T14:38:05.553Z"
---

# Check Tianyi Cloud Monitoring Availability

## When to use
Use this skill when the user asks whether a Tianyi Cloud (天翼云) server status monitoring platform exists, or otherwise asks about available Tianyi Cloud server monitoring capabilities (e.g., "Do you also have a status monitoring platform for the Tianyi Cloud server?").

## Guidance
1. Answer with an availability clarification based on the information available in the current task: a Tianyi Cloud operations management (运维管理) capability is understood to be present, but there is no evidence of an independent server status monitoring platform. Do not present the operations management capability or the absence of a monitoring platform as an independently verified system state; state it as what the current task's information supports.
2. Do not claim that an independent server status monitoring platform exists unless the current task itself provides evidence that one is in place.
3. Offer to inspect the operational surfaces consistent with the confirmed capability: server instances, ports, security groups, and available monitoring interfaces.
4. Keep the response to an availability clarification plus an inspection offer; do not report live monitoring results, dashboards, or status data unless the inspection is actually performed within the current task.

## Boundaries
- Applies only to availability inquiries about Tianyi Cloud server monitoring and the inspection offer described above; do not generalize to other cloud platforms or unrelated monitoring systems.
- Do not claim access to cloud accounts, credentials, consoles, or external monitoring dashboards based on this episode.
- Derived from a single completed turn; keep responses bounded to the evidenced availability clarification and inspection offer, and do not overgeneralize beyond this task type.
