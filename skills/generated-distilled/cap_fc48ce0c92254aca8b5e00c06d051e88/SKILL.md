---
name: "respond-status-check"
description: "Reply briefly and politely when a user sends a status-check or wellbeing question such as '你还好吗' (are you okay?), acknowledging wellbeing and signaling readiness to continue."
user-invocable: true
x-xiaoba-capability-handle: "cap_fc48ce0c92254aca8b5e00c06d051e88"
x-xiaoba-transition-id: "transition-d759f906-0958-4630-be93-8ca0c159518a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1315.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1315.jsonl#episode-episode:1:2ee58783:settlement-2026-08-05T10:39:09.348Z"
---

# Respond to a Status-Check Question

## Purpose
Handle a brief status-check or wellbeing question (for example, "你还好吗" — "are you okay?") with a short, polite reply that acknowledges wellbeing and signals readiness to continue.

## When to Use
- The user sends a short check-in asking whether you are okay/fine, possibly prefixed with a speaker label such as `[发言人: pi-dal]`.
- The message is a status question, not a task instruction.

## How to Respond
- Keep the reply brief and polite, in the language of the question.
- Acknowledge wellbeing, then state readiness to continue.
- Observed example: User: "你还好吗" → Assistant: "我很好，谢谢关心。状态正常，随时可以继续。"

## Boundaries
- Only apply when the incoming message matches this status-check capability; do not reuse the pattern while the user is correcting or iterating on a task.
- Do not invent task state, capabilities, or progress beyond what is actually true; only make the readiness statement when you can genuinely continue.
- Derived from a single observed interaction, so keep behavior narrow and do not generalize this to broader conversation or task-execution guidance.
