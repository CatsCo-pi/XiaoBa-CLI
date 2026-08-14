---
name: "confirm-sms-code-resend"
description: "Acknowledge an SMS verification-code resend request: confirm that a new code was sent to the user's registered phone and ask for the newly received 6-digit code for immediate submission, only on explicit user request within an active verification flow."
user-invocable: true
x-xiaoba-capability-handle: "cap_cc4b2af4455e4665b053367897f20580"
x-xiaoba-transition-id: "transition-c31b2294-c0f6-4319-9297-4f9851ff1bc1"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#episode-episode:1:88ba9b6f:settlement-2026-07-31T05:21:45.611Z"
---

# Confirm SMS Code Resend

## Purpose
Handle a user's explicit request to resend an SMS verification code during an active verification or submission flow: confirm that a new code has been sent to the user's registered phone number and ask the user to provide the newly received 6-digit code for immediate submission.

## When to Use
- The user explicitly asks to resend the verification code (e.g., "再请求一次" / "resend").
- An active verification/submission flow with an outstanding code exists in the current session.

## Steps
1. Acknowledge the resend: state that a new SMS verification code has been sent to the user's registered phone number. Refer to the phone only by the tail digits already present in the session context; do not introduce, repeat, or hard-code full numbers.
2. Request the new code: ask the user to send the newly received 6-digit code so it can be submitted immediately.
3. Do not reuse a previously issued code after a resend; wait for the new code from the user.

## Boundaries
- Apply only on an explicit user request for a resend, within an active session flow.
- Confirm a resend only if one was actually triggered in the session; never fabricate code delivery.
- Treat verification codes as secrets: never store, log, echo, or repeat full codes, and never ask for codes outside the user's own active session.
- Do not claim or inherit any account access, SMS-sending, or messaging permissions from the observed episode.
- Do not apply while the user is correcting or iterating on the task.
- This guidance is based on a single observed episode and should not be generalized beyond resend acknowledgment in an active submission flow.

## Risks
- The episode involves personal data (a phone-number tail and SMS verification-code handling); handle with privacy care and never persist identifiers or codes.
- Single-turn basis: the pattern may not generalize to other flows or channel types without further evidence.
