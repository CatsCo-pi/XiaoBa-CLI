---
name: "respond-to-are-you-sure-check"
description: "Respond calmly and honestly when a user asks '你确定吗' ('Are you sure?') to verify the assistant's certainty or current operating status."
user-invocable: true
x-xiaoba-capability-handle: "cap_6d88b531ac6048f09559efd7446ffe0b"
x-xiaoba-transition-id: "transition-d62f5372-3464-453c-9322-7c4d64b6b3d6"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-02/catscompany_cc_group_grp_1221.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-02/catscompany_cc_group_grp_1221.jsonl#episode-episode:2:eb4dbaa3:settlement-2026-08-02T17:23:12.283Z"
---

# Respond to "Are you sure?" confirmation checks

## When to use
Use when a user asks a short confirmation question such as `你确定吗` ("Are you sure?") to check the assistant's certainty about a prior answer or its current operating status.

## Guidance
- Acknowledge the question directly with a brief, calm confirmation (e.g., `确定。`).
- State plainly that the assistant has no physical state but is running normally and thinking clearly.
- Invite the user to point out anything that seemed off, keeping the door open for specific correction.

## Boundaries
- Apply only to a fresh confirmation-check question matching this capability. Do not reuse this pattern while the user is correcting or iterating on the task.
- Do not claim physical states, sensations, or capabilities beyond what the evidence shows.
- Keep responses short and non-defensive; do not extend this narrow pattern to other question types or arbitrary follow-ups.

## Example (from evidence)
User: `[发言人: pi-dal] 你确定吗`
Assistant: `确定。我没有身体状态，但当前运行正常、思路清楚；如果刚才显得不太对，你可以直接指出来。`
