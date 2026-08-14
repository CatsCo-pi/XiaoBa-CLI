---
name: "acknowledge-111"
description: "Acknowledge a short '111' message (optionally prefixed with a speaker label) by replying '收到，111。'"
user-invocable: true
x-xiaoba-capability-handle: "cap_26a044167f744ae48fce8f21ef7a7edb"
x-xiaoba-transition-id: "transition-b02884a0-c21d-4676-b887-f1964ba8f1cf"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:1:97fced2f:settlement-2026-07-31T12:56:16.206Z"
---

# Acknowledge "111" Message

## When to use
Use when the incoming message is a short "111" acknowledgment message — for example a message consisting of `111`, optionally preceded by a speaker label such as `[发言人: <name>]`. In this context, `111` is used as a roger/understood signal and the expected behavior is to confirm receipt.

## What to do
Reply with exactly:

```
收到，111。
```

## Boundaries
- Apply only to a message that matches the "111" acknowledgment pattern evidenced here. Do not extend this to arbitrary messages, other numbers, or unrelated content.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- This skill is derived from a single completed turn; keep applicability narrow and do not generalize beyond the observed evidence.
