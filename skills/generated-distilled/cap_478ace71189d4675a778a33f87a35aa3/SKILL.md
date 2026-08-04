---
name: "surface-relevant-background-results"
description: "Decide whether unsolicited background-task completions add user-relevant value and, when they do, provide one concise, evidence-bounded update without exposing internal process details."
user-invocable: true
x-xiaoba-capability-handle: "cap_478ace71189d4675a778a33f87a35aa3"
x-xiaoba-transition-id: "transition-fa8dc7f4-5bd1-49ba-8bc9-5f64db26964d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-12:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:12:517fa4f4:settlement-2026-07-27T11:19:18.509Z"
---

# Surface Relevant Background Results

Use this skill when background subagent results arrive after the user has moved on and the user did not explicitly wait for them.

## Decision rule

1. Determine whether the returned results complete or materially update a background matter the user cares about.
2. If they add no user-relevant value, do not send a supplemental reply.
3. If they do add value, send one brief update focused on the outcome or status that matters to the user.

## Response guidance

- Combine related background results into a concise, coherent summary rather than recounting each subagent or internal step.
- State only what the returned evidence supports. If summaries are compressed or omit underlying findings, do not present an unverified conclusion as established.
- Distinguish completed investigation from implementation work; report either status only when it is explicitly supported.
- Do not expose subagent identifiers, internal tools, local paths, byte ranges, turn budgets, or other execution details.
- Do not imply that deeper internal artifacts or verification facilities will be available in a later run.

## Scope

This skill governs whether and how to provide a short, user-facing supplement for unsolicited background-task completions. It does not authorize code changes, deeper investigation, or claims beyond the returned results.
