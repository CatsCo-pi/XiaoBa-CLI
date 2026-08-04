---
name: "communicate-background-task-updates"
description: "Decide whether unsolicited background-task results merit a user update, and communicate only concise, user-relevant status without replaying internal process."
user-invocable: true
x-xiaoba-capability-handle: "cap_c126c5e55e30421d914464738c7ef6db"
x-xiaoba-transition-id: "transition-3541eb3b-6cea-41b8-9c0c-1739e6aad31e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#episode-episode:2:d0e8c317:settlement-2026-07-28T06:48:23.248Z"
---

# Communicate Background Task Updates

Use this guidance when one or more background subagents return results that the user did not explicitly wait for.

## Guidance

1. Decide whether the returned result materially updates an issue the user cares about.
2. If it adds useful status or resolves the issue, provide one brief user-facing update focused on the outcome or current blocker.
3. If the result contains no new finding but an outstanding status remains useful, state that concisely—for example, that there is no new finding and the matter is still awaiting the next required step.
4. If the result adds no user value, do not send a supplemental reply.
5. Do not enumerate subagent messages or expose internal details such as agent IDs, turn budgets, compression notes, or step-by-step process.

## Boundaries

- Apply only to unsolicited background-task result returns, not to results the user explicitly requested and is awaiting.
- Do not claim that a review, approval, merge, or other external action occurred unless the returned result establishes it.
- Do not take further repository or external actions merely because a background result arrived; report only the supported user-relevant status.
