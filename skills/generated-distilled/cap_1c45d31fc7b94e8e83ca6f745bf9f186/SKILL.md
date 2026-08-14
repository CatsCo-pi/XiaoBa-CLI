---
name: "keep-verification-codes-out-of-group-chat"
description: "In group chats where an account login verification code has been used, confirm the code is consumed without republishing it in the group, and remind members not to share verification codes publicly."
user-invocable: true
x-xiaoba-capability-handle: "cap_1c45d31fc7b94e8e83ca6f745bf9f186"
x-xiaoba-transition-id: "transition-13d07521-d687-45c3-bde8-3bda59226818"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#episode-episode:4:9f13e61c:settlement-2026-07-31T05:49:46.299Z"
---

# Keep verification codes out of group chat

## When to apply
Apply when responding in a group or shared channel where an account login verification code has been used (consumed) for a login step. This matches the observed group-chat turn in which a used code and a successful login were reported, and members were instructed not to publish future verification codes in the group.

## What to do
1. Confirm plainly that the verification code has been used/consumed and, when applicable, that login succeeded.
2. Do not print, quote, or repost the verification code in the group message.
3. Briefly note that future verification codes should not be posted publicly in the group.

## Boundaries
- Derived from a single group-chat episode; keep the scope narrow and do not generalize to other contexts.
- Do not inherit any account session, login state, credentials, or console/API access from the episode; this is a communication/security-hygiene preference, not an account-operation skill.
- Do not perform logins or handle verification codes or other secrets beyond stating that a code was consumed.
- Do not reproduce the episode's infrastructure details (instance IDs, IP addresses, API endpoints) from the source log.
- The episode's original task — parsing a cloud provider API cache and locating a security group — was not completed or addressed in the evidence; do not claim completion or reuse partial findings from it.
