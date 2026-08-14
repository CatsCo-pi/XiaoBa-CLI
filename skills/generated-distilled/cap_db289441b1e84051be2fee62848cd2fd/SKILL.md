---
name: "reply-second-item"
description: "Reply when the user selects the second item (第二条) from an enumerated list in the current conversation; the observed reply was 'reply 2'."
user-invocable: true
x-xiaoba-capability-handle: "cap_db289441b1e84051be2fee62848cd2fd"
x-xiaoba-transition-id: "transition-2b532da7-e1a6-4d62-bd7d-62579a68604a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/feishu/2026-07-30/feishu_session_v2_feishu_group_oc_group.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/feishu/2026-07-30/feishu_session_v2_feishu_group_oc_group.jsonl#episode-episode:2:5b7a77fd:settlement-2026-07-30T13:25:11.896Z"
---

# Reply to Second-Item Selection (第二条)

## When to use
- The user sends the message "第二条" ("the second item") as a selection from an enumerated list or numbered options already present in the current conversation.

## What to do
- Reply with the identifier of the second item. In the observed episode, the assistant reply was "reply 2" (i.e., the reply text was "2").
- Do not invent list content: if the numbered list or options that "第二条" refers to are not already present in the current conversation, ask for them instead of guessing.

## Boundaries
- This pattern comes from a single completed exchange and applies only to this second-item selection pattern. Do not generalize it to other list positions, other phrasings, or arbitrary "second item" requests outside an enumerated list context.
- Do not apply the pattern while the user is correcting or iterating on the task; re-read their latest message first.
- The excerpt does not include the list or preceding context that defines what "第二条" refers to, and it contains no explicit user confirmation. The episode's eligible settlement reflects only that no contradiction signal was present at the deadline; do not treat it as independent user feedback.
