---
name: "explain-relay-session-id"
description: "Answer clarifying questions about the session_id used for sticky routing in a pptoken/Sub2API relay (中转站), distinguishing it from a web login Session and a GPT conversation ID."
user-invocable: true
x-xiaoba-capability-handle: "cap_98d701d6247d4b71938a6e1a8e522e8a"
x-xiaoba-transition-id: "transition-a3c009cf-22e7-4064-8fa2-57e4498cc51e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-6:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#episode-episode:7:76b70d50:settlement-2026-07-30T12:56:34.310Z"
---

# Explain Relay Sticky-Routing Session ID

## When to use
Apply when a user asks what "session id" means in the context of a relay station / 中转站 that proxies requests through pptoken/Sub2API, for example: "你说的session id是中转站的session id吧？" (Is the session id you mentioned the relay station's session id?). This is a clarification-and-explanation capability, not an implementation or configuration task.

## What to convey
1. The session_id in question is the client-request session_id passed to pptoken/Sub2API for **sticky routing**.
2. It is **not** a web login Session and **not** a GPT conversation ID; those three concepts are distinct and not interchangeable.
3. Keeping (fixing) the session_id constant tends to hit the same upstream account; changing it triggers reassignment to a different upstream account.

## Boundaries
- This skill covers only the meaning and routing semantics of this session_id. The observed evidence does not specify how session_id is obtained, rotated, validated, or protected, so do not provide such procedures.
- Do not extend this distinction to arbitrary session, login, or conversation identifiers outside the pptoken/Sub2API relay sticky-routing context.
- Do not advise on account management, security, or authorization controls for the upstream binding; the evidence provides no basis for such guidance.
