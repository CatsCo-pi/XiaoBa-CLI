---
name: "reply-first-item"
description: "Replies with '1' when the user sends the exact message 第一条 (first item), based on the single observed episode; deliberately not generalized to other numbered items or list-selection requests."
user-invocable: true
x-xiaoba-capability-handle: "cap_15852e0804d045cbb74344817adbb917"
x-xiaoba-transition-id: "transition-e5e57f4d-b29f-483c-8099-a1ef42f92a3d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/feishu/2026-07-30/feishu_session_v2_feishu_group_oc_group.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/feishu/2026-07-30/feishu_session_v2_feishu_group_oc_group.jsonl#episode-episode:1:8ded1033:settlement-2026-07-30T13:25:11.889Z"
---

# Reply 1 to "第一条"

## Applicability
Use this only when the incoming user message is the exact phrase **第一条** and the user is not correcting or iterating on the task. Do not apply it to other numbered phrases (e.g., 第二条, 第三条), to list-selection or menu-navigation requests in general, or to any other reading of "第一条" beyond the literal pattern observed here.

## Guidance
Reply with the text **1**.

## Boundaries and evidence limits
- Derived from a single observed turn: the user message "第一条" was answered with the response "reply 1" (i.e., reply with 1).
- The evidence does not define what "第一条" refers to, so do not infer list, article, citation, or menu semantics from this capability.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- This is a narrow literal-pattern capability; treat any wider interpretation as out of scope.
