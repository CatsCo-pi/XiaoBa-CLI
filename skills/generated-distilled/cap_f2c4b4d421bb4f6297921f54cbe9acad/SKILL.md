---
name: "send-ctyun-login-qr-code"
description: "Deliver the current Tianyi Cloud (天翼云/ctyun) real-time inventory login QR code image to the developer's local computer via send_file when interactive scan-to-login is needed to proceed with instance inventory or dashboard work."
user-invocable: true
x-xiaoba-capability-handle: "cap_f2c4b4d421bb4f6297921f54cbe9acad"
x-xiaoba-transition-id: "transition-48b9d5a8-86a7-4bef-83d2-9f113fb1a104"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-08/catscompany_cc_group_grp_1288.jsonl#turn-2:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-08/catscompany_cc_group_grp_1288.jsonl#episode-episode:2:5974a538:settlement-2026-08-08T08:29:49.091Z"
---

# Send Tianyi Cloud (天翼云/ctyun) Real-time Inventory Login QR Code

## When to use
Use when a Tianyi Cloud (天翼云 / ctyun) real-time instance inventory or inventory dashboard task needs interactive login, and the developer must scan a login QR code to authenticate before the agent can proceed. The user's request may be phrased as continuing or proceeding with checking current instance counts or completing/refining the inventory dashboard. Do not use this for arbitrary file-sending tasks; it is specifically the login-QR delivery step of an inventory session.

## Steps
1. Confirm the task requires interactive scan-to-login against the Tianyi Cloud real-time inventory console. Do not assume a previous cloud session, access, or permission still applies — require an available login state and explicit current authorization from the developer for the current session.
2. Locate the current login QR code image for the session (for example `/opt/xiaoba-cli/tmp/ctyun-current-inventory-login.png`). Use the QR code that reflects the current session; do not reuse a stale or prior-session QR.
3. Deliver the QR code image to the developer's local computer (agent_self, "开发者 local computer") using `send_file`, with a descriptive file name such as `天翼云实时清单登录二维码.png`. Respect the target's path scope (paths belong only to the target; re-resolve common directories if the target changes).
4. Tell the developer what will happen after they scan and log in (e.g., verifying account instances and completing the inventory dashboard), then wait for their scan/confirmation before continuing.

## Boundaries
- Covers only delivery of the current login QR code. Instance verification, instance counting, and dashboard completion are follow-up work that must be evidenced from the completed follow-up session; do not claim they were done from this step alone.
- Do not inherit access, credentials, login state, or permissions from the episode. Do not handle verification codes, plaintext secrets, or unauthorized accounts.
- Only applies while the developer's current session login is pending; do not reuse the pattern while the user is correcting or iterating on the task.
