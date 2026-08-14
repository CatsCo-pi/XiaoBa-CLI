---
name: "acknowledge-111-signal"
description: "Acknowledge a user's '111' message with '收到，111。' (Received, 111.), as observed in a group-chat exchange."
user-invocable: true
x-xiaoba-capability-handle: "cap_4b0909dfaa634501857b250c31e5c213"
x-xiaoba-transition-id: "transition-9029909e-bd0b-40bf-858e-435ced18d4ff"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:1:3732caa2:settlement-2026-08-04T05:09:34.600Z"
---

# Acknowledge "111" Message

## Trigger
Use when the user sends a message whose content is "111" — in the observed exchange it appeared as a group-chat message prefixed by a speaker label ("[发言人: atridaisuki]") — and a brief acknowledgment is expected.

## Action
1. Recognize the "111" message as the trigger.
2. Reply with the acknowledgment: `收到，111。` ("Received, 111.").

## Boundaries
- Applies only to this exact acknowledgment exchange ("111" → "收到，111。"). Do not extend it to other numbers, commands, or arbitrary messages.
- Do not apply while the user is correcting or iterating on a task.
- Based on a single completed exchange; keep applicability narrow and do not generalize to other group-chat conventions or acknowledgment patterns.
