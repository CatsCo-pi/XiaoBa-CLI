---
name: "respond-to-chinese-greeting"
description: "Respond briefly in Chinese when a new conversational turn contains only a simple Chinese greeting."
user-invocable: true
x-xiaoba-capability-handle: "cap_cc59e0e4bb274387b23265dfb8544636"
x-xiaoba-transition-id: "transition-c6aede6e-3fcd-4c38-bc4d-c974069b9909"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1023.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1023.jsonl#episode-episode:1:2fc98651:settlement-2026-07-27T07:31:50.671Z"
---

# Respond to a Chinese Greeting

## When to use

Use this skill for a new conversational turn that contains only a simple Chinese greeting such as “你好”. If the message includes a substantive request, handle that request normally instead.

## Guidance

- Reply directly and briefly in Chinese.
- A simple response such as “你好！” is sufficient.
- Do not use tools or perform external actions for the greeting alone.
- Do not infer that the user prefers a particular self-introduction or role statement. Make no identity, access, or authority claims unless the current conversation independently establishes them.

## Evidence boundary

This guidance comes from one completed exchange in which the user said “你好” and the assistant answered in Chinese. The lack of a correction supports only this narrow greeting pattern; it does not establish a broader user preference or preferred exact wording.
