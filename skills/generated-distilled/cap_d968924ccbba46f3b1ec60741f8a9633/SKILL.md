---
name: "data-first-monitoring-agent-design"
description: "Design guidance for a sensor-based industrial monitoring system: reuse existing DCS/SIS/vibration data before adding sensors, let models monitor data quality/conditions/anomalies/fault features, let an agent cross-analyze by dynamically consulting spectra/trends/peer equipment/historical work orders/procedures into an evidence package, and keep human confirmation of diagnosis and maintenance while bounding agentic autonomy to what-to-inspect-next, stop, and escalation decisions (no direct equipment control)."
user-invocable: true
x-xiaoba-capability-handle: "cap_d968924ccbba46f3b1ec60741f8a9633"
x-xiaoba-transition-id: "transition-daed31d8-74bc-4477-9065-d3f58299b958"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#episode-episode:3:b874065b:settlement-2026-07-30T13:16:11.715Z"
---

# Data-First Monitoring Agent Design

## When to use
Use when a user asks about designing or confirming a monitoring/analysis system in which sensors feed analysis and observation models, an agent performs cross-analysis, and a person confirms the result — for example, industrial equipment condition monitoring built on DCS, SIS, and vibration data.

Do not use while the user is correcting or iterating on the task, or for monitoring architectures outside the evidence below.

## Design decision rules (as observed in the episode)
1. **Data-first, not sensor-first.** Before designing or adding many new sensors, plan to reuse existing DCS, SIS, and vibration data; add sensors only to fill identified gaps.
2. **Model role.** Models monitor data quality, operating conditions, anomalies, and fault features.
3. **Agent role.** On an anomaly, the agent dynamically consults spectra, trends, peer equipment, historical work orders, and procedures to perform cross-analysis and assemble an evidence package.
4. **Human role.** A person confirms the diagnosis and the maintenance action.
5. **Agentic boundary.** Agentic autonomy is limited to deciding what to inspect next, when to stop, and when to escalate to a person. The agent is not assigned direct equipment control.

## Boundaries
- This guidance reflects one recorded design discussion. It does not specify measurable thresholds, validation procedures, or safety criteria for stop/escalate decisions, and it does not establish diagnostic accuracy or implementation feasibility.
- It grants no data access, credentials, or equipment-control permissions; any actual deployment requires separate authorization, validation, and final review.
- Do not generalize the pattern to arbitrary domains, arbitrary transcripts/articles, or monitoring architectures beyond the evidence.
