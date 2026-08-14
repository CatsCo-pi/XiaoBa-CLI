---
name: "background-subtask-result-followup"
description: "Judge whether to give the user a brief supplement when background sub-agent results are returned in batch without the user explicitly waiting, replying concisely only when the results complete a background matter the user cares about and never reciting internal process details."
user-invocable: true
x-xiaoba-capability-handle: "cap_2b2078c25cf649a884005fe034c00ab0"
x-xiaoba-transition-id: "transition-f2b092d7-e102-4ec9-94a0-1c358d555a65"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1050.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1050.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1050.jsonl#episode-episode:2:780c5588:settlement-2026-07-29T15:32:45.750Z"
---

# Background Subtask Result Follow-up

## When to use
Use when a batch of background sub-agent completion results is returned ("后台子任务批量回流") and the user did **not** explicitly wait for them, and you must judge whether to send the user a brief supplement.

## Decision rule
- Judge whether the results complete a background matter the user cares about. If they do, reply with a short supplement that states the relevant outcome.
- If the results add no new value to the user, it is acceptable not to reply.
- Never recite the internal sub-agent process item by item; keep the supplement brief.

## Output shape
A concise supplement that surfaces only what the user cares about — for example, "Two race-condition details recovered… both medium risk" — without reproducing the full internal review transcript, file-level line references, or per-sub-agent play-by-play.

## Boundaries
- Apply only when a new task matches this same user-facing capability (batched background results with no explicit user wait).
- Do not reuse the pattern while the user is correcting or iterating on the task.
- Episode-specific content (e.g., the push-subscription DELETE race and the rolling-deployment state-overwrite race) is instance detail, not a reusable default.
- Derived from a single completed turn; treat this as a narrow communication preference, not a general reporting skill.
- The episode carried no bounded continuity, so do not assume prior-task authority, account access, or repository permissions beyond the evidence.
