---
name: "tianyi-cloud-login-page-screenshot"
description: "Send a screenshot of the current Tianyi Cloud login page and explain account-password login status (credentials in protected storage, never displayed; SMS-login default tab) when the user asks about the account password and requests a screenshot."
user-invocable: true
x-xiaoba-capability-handle: "cap_0eff07a271f445b1bd0b6ef22ca9db4b"
x-xiaoba-transition-id: "transition-21165e95-c9e5-4278-aec8-1df5fc283f6b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#turn-4:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#episode-episode:5:461dd9f5:settlement-2026-07-31T03:00:55.381Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1085.jsonl#turn-4:user-intent"
---

# Tianyi Cloud Login Page Screenshot

## When to use
Use this when the user (for example a group member) asks whether the account password is known and requests a screenshot of the Tianyi Cloud (天翼云) account login page — e.g., "你知道账号密码吗？……账号密码登录你截图给我看吗？".

## What to do
1. Obtain a screenshot of the current Tianyi Cloud login page and send it to the user (e.g., via `send_file` with the image file). Give the delivered file a descriptive name (e.g., 天翼云当前登录页.png).
2. In the reply, state that the account password is held in protected storage: it can be used for login flows but will not be displayed or shared.
3. If observed at execution time, note the page state — for example, the default tab is "短信登录" (SMS login) and the password field only appears after switching to "账号登录" (account login). Check the actual page state rather than assuming it.

## Boundaries
- Only apply when the request matches this capability: the user asks about the Tianyi Cloud account password and requests a screenshot of the login page. Do not extend to other cloud services, arbitrary screenshots, or general account questions.
- Never display, echo, or share the actual password, verification codes, or any plaintext secret.
- Do not inherit credentials, access, or permissions from the original episode. Only proceed when the current runtime legitimately has access to the protected credential store and the login page; otherwise state that access is unavailable.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- The screenshot must reflect the login page at execution time; do not hard-code tab state or page content.
