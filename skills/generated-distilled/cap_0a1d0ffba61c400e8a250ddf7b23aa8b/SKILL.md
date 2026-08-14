---
name: "explain-tianyi-cloud-slider-verification"
description: "Explain to a user why a previously working Tianyi Cloud operation now requires slider verification, clarifying it is not necessarily due to too many logins and noting possible triggers."
user-invocable: true
x-xiaoba-capability-handle: "cap_0a1d0ffba61c400e8a250ddf7b23aa8b"
x-xiaoba-transition-id: "transition-71ffc5e5-cb3d-4705-9c21-00582cf01e16"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-5:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#episode-episode:5:99c20681:settlement-2026-07-30T09:26:11.175Z"
---

# Explain Tianyi Cloud Slider Verification

## Trigger

Apply when a user asks why a previously working Tianyi Cloud (天翼云) operation no longer works, for example asking whether it is because of too many logins.

## Guidance

When responding to such a question:

1. Clarify that it is not necessarily due to too many logins. State that the currently confirmed situation is that Tianyi Cloud risk control (风控) requires slider verification (滑块验证).
2. Note the possible triggers: a new session, a change in the login environment, or repeated short-term requests. The page did not specify the exact reason.
3. Explain why it worked previously: the verification check was simply not triggered at that time.
4. Do not speculate about causes beyond what the page or evidence states. Keep the explanation limited to the slider/risk-control verification situation.

## Boundaries

- Only apply when the user is asking about a Tianyi Cloud operation that previously worked and now faces slider/risk-control verification.
- Do not extend this explanation to other cloud services, other login mechanisms, or general authentication failures without supporting evidence.
- This is a diagnostic explanation only. Do not inherit any account access, credentials, or session state from any prior episode; never handle verification codes or plaintext secrets, and do not attempt to bypass the verification.
- Do not reuse this pattern while the user is actively correcting or iterating on the task.
