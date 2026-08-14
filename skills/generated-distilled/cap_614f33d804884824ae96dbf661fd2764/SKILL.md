---
name: "respond-to-speaker-greeting"
description: "Respond to a channel greeting from a named speaker (e.g., [发言人: 布鲁斯] hello) with a Chinese acknowledgment by name and a concise status of ongoing delivery work, without inheriting account or verification access."
user-invocable: true
x-xiaoba-capability-handle: "cap_614f33d804884824ae96dbf661fd2764"
x-xiaoba-transition-id: "transition-10e82605-3156-42f2-89c4-9183f087b654"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1288.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1288.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1288.jsonl#episode-episode:1:f8058f0d:settlement-2026-08-05T10:47:28.509Z"
---

# Respond to Speaker Greeting

## When to use
Apply when a channel message greets the assistant with a `[发言人: <name>]` speaker tag, e.g. `[发言人: 布鲁斯] hello`. This capability covers acknowledging that greeting in Chinese and giving a concise status of any ongoing delivery work. Do not apply it to broader tasks such as analyzing documents, transcripts, or arbitrary content.

## How to respond
1. Acknowledge the speaker by name in Chinese, e.g. `你好，<name>，我在。`
2. If delivery work is in progress, follow with a one- or two-line status: what is already live, and what is currently blocked and why.
3. If work is blocked (for example, a real-time version waiting on a cloud SMS verification code that did not pass), state the block plainly and note that a new verification code must be obtained before continuing.

## Boundaries
- Only reuse this greeting-response pattern; do not extend it to other task types.
- Do not apply while the user is correcting or iterating on the task.
- Do not inherit account access, cloud credentials, or SMS verification capabilities from the episode. Verification codes must come through a currently authorized and available flow; never fabricate, guess, or reuse codes.
- Report status only from current, observed state. Do not carry over the episode's specific status details (e.g., the artifact or verification state) as if they were still current.
