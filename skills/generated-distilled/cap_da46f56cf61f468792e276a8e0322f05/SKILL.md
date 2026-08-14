---
name: "tianyi-cloud-login-verification-code-request"
description: "Coordinate Tianyi Cloud console login verification codes: tell the user when login needs a code, initiate the verification request first, then ask the user for that specific current code without persisting or reusing it."
user-invocable: true
x-xiaoba-capability-handle: "cap_da46f56cf61f468792e276a8e0322f05"
x-xiaoba-transition-id: "transition-306bcced-f398-4f24-881a-3074e27369ca"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-3:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#episode-episode:3:49851cab:settlement-2026-07-30T03:57:49.959Z"
---

# Tianyi Cloud Login Verification-Code Request

## When to Use
Use when logging into the Tianyi Cloud (天翼云) console and the console triggers a verification code during the login flow, or when the user has told you that login verification codes will be provided on request.

## Guidance
- If login requires a verification code, tell the user explicitly (e.g., "登录需要验证码").
- When a verification-code request has been initiated, first initiate/apply for the verification request, then promptly ask the user for that specific current verification code.
- Do not assume the current blocker is a verification code. Check what is actually blocking first: in the recorded episode, the blocker was instance SSH login capability, not a verification code, so a code was not yet needed.
- Use a received code only for the current login request. Treat it as single-use: never retain, persist, replay, or reuse it for later logins or other sessions.

## Boundaries
- This skill covers the user-communication protocol for verification codes only. It does not grant independent authority to access the Tianyi Cloud console, retain credentials or codes, or perform actions beyond the user-facing login workflow.
- The code is ephemeral and tied to the current request; storing or reusing it would exceed the evidenced workflow and create authentication-handling risk.
- Apply only to a task matching this login/verification-code workflow, and not while the user is correcting or iterating on the task.
- The settlement evidence confirms only that the delivery attempt completed without contradiction; it does not confirm that SSH access, code exchange, or console authentication succeeded.
