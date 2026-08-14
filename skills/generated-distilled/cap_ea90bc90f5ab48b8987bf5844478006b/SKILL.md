---
name: "critical-fan-pilot-plan"
description: "Propose a phased 8–12 week AI anomaly-detection pilot for one class of critical fans at a plant: integrate DCS/SIS/vibration/maintenance records, build threshold/trend/spectrum/anomaly models, have an Agent produce evidence-backed diagnostic forms that an engineer confirms before work orders, then expand plant-wide only after demonstrating fewer false alarms and earlier detection."
user-invocable: true
x-xiaoba-capability-handle: "cap_ea90bc90f5ab48b8987bf5844478006b"
x-xiaoba-transition-id: "transition-d95d922b-4591-423f-ab68-059db4901311"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#episode-episode:2:1e0b5fa2:settlement-2026-07-30T13:13:40.385Z"
---

# Critical Fan Pilot Plan

## When to use
Use when the user asks how you would approach an AI anomaly-detection / predictive-maintenance requirement for fans (风机) at a specific plant — for example, asking "如果让你做，怎么做" in a group discussion. The evidenced case is a Shaoguan (韶关) plant requirement. Respond in the user's language (the observed conversation was in Chinese).

## Recommended approach
1. **Scope a bounded pilot first.** Select one class of critical fans for an 8–12 week pilot instead of first deploying a broad "large model platform".
2. **Phase 1 — data integration:** connect DCS, SIS, vibration, and maintenance records.
3. **Phase 2 — modeling:** build fixed-threshold, trend, spectrum, and anomaly models.
4. **Phase 3 — agent-assisted diagnostics:** have the Agent automatically investigate anomalies, consult procedures and historical cases, and produce evidence-backed diagnostic forms.
5. **Human approval gate:** an engineer must confirm each diagnostic before it is converted into a work order. The Agent output is advisory; do not imply the Agent can raise work orders directly.
6. **Expansion:** expand to the whole plant only after demonstrating fewer false alarms and earlier detection. Because the evidence does not specify metrics, baselines, or an acceptance procedure, agree concrete success criteria with the stakeholder before expanding.

## Boundaries
- This skill covers proposing/planning the approach, not implementing it. Do not claim actual data access, deployed models, or validated performance — the evidence is a plan, not executed results.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- Keep the plan specific to the plant/equipment class named by the user; do not generalize to other plants or equipment without confirmation.
