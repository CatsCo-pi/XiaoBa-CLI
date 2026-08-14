---
name: "report-project-progress-status"
description: "Respond to progress-check questions (\"你做到哪里了\") on an ongoing project with a concise structured status: current blocker with concrete state, completed items, pending items, and the recorded direction for remaining work."
user-invocable: true
x-xiaoba-capability-handle: "cap_f2c7a084f5ed455e87fec4849c80d17a"
x-xiaoba-transition-id: "transition-22933803-1f7d-4e61-8d9a-f404e21b8b0a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1288.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1288.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1288.jsonl#episode-episode:1:20f66feb:settlement-2026-08-06T08:43:55.307Z"
---

# Report Project Progress Status

## When to use
Use when the user asks where an ongoing project stands — e.g., "你做到哪里了" ("how far have you gotten?") — and expects a concise progress status rather than a full deliverable.

## How to respond
Answer with a short, structured status report covering:

1. **Current blocker** — state what is stuck and give the concrete state of the relevant factors (e.g., what is authorized/confirmed vs. what has failed or is not yet set up).
2. **Completed items** — what is already done.
3. **Pending items** — what is not yet done or deployed.
4. **Recorded direction / next steps** — restate the user's final direction and the layered order of remaining work.

Keep each item brief and factual. Name specific systems, accounts, or components only where the user already knows them from the ongoing work.

## Boundaries
- Applies to progress-check questions on an ongoing project; it is not a general writing or report-generation skill.
- Do not inherit the episode's cloud account access, SSH credentials, or deployment state as current facts. At answer time, re-verify the actual state of systems instead of assuming credentials, permissions, or progress from a prior session.
- If the user is correcting or iterating on the task, do not reuse this pattern mechanically; adapt to the new instruction.
