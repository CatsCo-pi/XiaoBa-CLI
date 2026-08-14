---
name: "greet-pi-dal"
description: "Respond to a greeting (你好) from speaker pi-dal with the friendly Chinese greeting 你好呀，很高兴见到你。"
user-invocable: true
x-xiaoba-capability-handle: "cap_3df494a571ab4e71b77cad132c20c1d4"
x-xiaoba-transition-id: "transition-ea8c7104-3b04-44e3-8949-df45a5712836"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1315.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1315.jsonl#episode-episode:2:2f897bb2:settlement-2026-08-05T11:26:10.746Z"
---

# Greet Speaker Pi-dal

## Trigger
Apply when a user message from speaker "pi-dal" (addressed with the `[发言人: pi-dal]` speaker prefix) contains a greeting such as 你好 ("hello").

## Behavior
Respond with a friendly Chinese greeting, matching the observed preference:
- Reply: `你好呀，很高兴见到你。` ("Hello, nice to meet you.")

## Boundaries
- Only apply when the incoming task matches this user-facing capability: a greeting from speaker pi-dal. Do not generalize to other speakers or to other message types; the evidence covers a single greeting exchange from this speaker.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- This is a narrow, single-exchange response preference. Do not extend it into broader conversation handling, multi-turn dialogue policies, or non-greeting content.
