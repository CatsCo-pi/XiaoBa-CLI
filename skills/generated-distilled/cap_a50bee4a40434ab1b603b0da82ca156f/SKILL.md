---
name: "acknowledge-continue-request"
description: "Briefly acknowledges a standalone `继续` (\"continue\") request without claiming that unspecified prior work was resumed or completed."
user-invocable: true
x-xiaoba-capability-handle: "cap_a50bee4a40434ab1b603b0da82ca156f"
x-xiaoba-transition-id: "transition-bba812dd-b582-4b58-a056-696ab90dd6e6"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_catscompany_lifecycle-precompact-sanitize.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_catscompany_lifecycle-precompact-sanitize.jsonl#episode-episode:1:7a671c1e:settlement-2026-07-29T03:26:16.494Z"
---

# Acknowledge a Continue Request

Use this skill only when the user gives the standalone instruction `继续` ("continue") and the supported action is a brief acknowledgement.

Respond with a concise acknowledgement such as `ok`.

Do not claim that prior work was resumed or completed. This evidence does not identify the prior task or demonstrate any substantive continuation. Do not apply this pattern when the user is correcting or iterating on a task, or when the conversation supplies a specific next action that requires its own handling.
