---
name: "software-first-industrial-analytics"
description: "Plan a software-only industrial analytics solution that connects existing system data interfaces (e.g., DCS, SIS, vibration monitoring, maintenance systems), builds data-quality, operating-condition, anomaly, and specialist diagnostic models, and delegates advanced cross-domain analysis to an Agent — adding hardware later only if existing data coverage, sampling frequency, or quality is insufficient."
user-invocable: true
x-xiaoba-capability-handle: "cap_7c97a71666394a9fa7ca7e073565be7f"
x-xiaoba-transition-id: "transition-876a8171-5804-400c-bbf4-48d03202c95b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#turn-4:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#episode-episode:4:cd38c021:settlement-2026-07-30T13:33:55.860Z"
---

# Software-First Industrial Analytics

## When to use
Use when the user asks whether an industrial monitoring or analytics solution can avoid adding new hardware — relying only on existing data interfaces, the necessary models, and an Agent for advanced analysis. This is a planning/advisory capability for shaping a software-only analytics approach; it is not a hardware-design or implementation skill.

## Guidance
1. When the user asks for a hardware-free option, recommend a software-first solution: connect only the existing systems (e.g., DCS, SIS, vibration monitoring, maintenance systems) through their existing data interfaces, without deploying new sensors.
2. Structure the software solution around models: data quality, operating condition, anomaly detection, and specialist diagnostic models.
3. Assign the advanced analysis — across data, procedures, and historical cases — to an Agent.
4. State the prerequisite condition explicitly: the software-only approach is viable only when the existing data has adequate measurement points, sampling frequency, and quality. If those conditions are not met, supplement with hardware later rather than starting by deploying sensors broadly.

## Boundaries
- Applies only when the task matches this user-facing capability: planning a software-only industrial analytics approach from existing data interfaces.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- Do not overclaim: the evidence establishes that this recommendation was delivered and accepted without contradiction; it does not document independent technical validation of the architecture's feasibility or performance.
- Do not extend to hardware design, sensor procurement, system integration work, or implementation details that are not present in the evidence.
