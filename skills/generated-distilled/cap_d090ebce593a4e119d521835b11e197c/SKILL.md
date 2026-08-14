---
name: "tianyi-cloud-login-qr"
description: "Initiate a Tianyi Cloud App login when a user requests a new cloud instance: generate and send the login QR code to the current chat and wait for the user to scan and confirm before any configuration review or instance submission."
user-invocable: true
x-xiaoba-capability-handle: "cap_d090ebce593a4e119d521835b11e197c"
x-xiaoba-transition-id: "transition-fe7bd4de-55ef-43fc-bcbc-06a81299aa34"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-7:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#episode-episode:7:c9751df7:settlement-2026-07-30T10:37:59.557Z"
---

# Tianyi Cloud App Login QR (天翼云登录二维码)

## When to use
Use when, in the current chat, the user requests the creation of a new Tianyi Cloud (天翼云) instance (e.g., "我要创建一台新的，新建一台") and an authenticated login session is required. This skill covers only initiating the login flow and awaiting the user's confirmation. It does **not** cover instance submission or provisioning.

## What to do
1. Generate the Tianyi Cloud App login QR code image (`天翼云新建实例登录二维码.png`) for the current session.
2. Send the QR code image to the current chat (e.g., via `send_file` with the file at `/opt/xiaoba-cli/tmp/天翼云新建实例登录二维码.png`).
3. Tell the user the QR code has been sent and ask them to scan it with the Tianyi Cloud App and reply "已确认" after confirming the login.

## What to do after confirmation
Only after the user confirms the login: review image, disk, network, and price choices with the user. Do not submit the new instance without explicit user approval and currently valid authorization.

## Boundaries
- Applies only while the user is actively requesting a new instance in this chat; do not reuse the pattern while the user is correcting or iterating on the same task.
- Requires explicit current authorization and an available login state. Do not inherit permissions or access from this episode; never handle verification codes, plaintext secrets, or unauthorized accounts.
- Do not claim that an instance was created. In the evidence underlying this skill, only the QR code was delivered and login confirmation was still pending; no configuration review, submission, or created instance was observed.
- Do not select configuration or submit the instance before the user confirms login and approves the choices.
