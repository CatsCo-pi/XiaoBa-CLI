---
name: "expose-device-in-session"
description: "Troubleshoot device visibility in the current session: when the assistant cannot read a path on a device, instruct the user to reconnect the client session and select the target device in the device picker instead of requesting file permissions."
user-invocable: true
x-xiaoba-capability-handle: "cap_9835b647e41c4a619fe82551732f25a5"
x-xiaoba-transition-id: "transition-99cfd1df-4f65-4200-8f66-7fb7389dc578"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1098.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1098.jsonl#episode-episode:3:07f96759:settlement-2026-08-04T04:44:57.690Z"
---

# Expose Device in Session

## When to use
Use when a user asks how to grant the assistant permission to read files on a device (e.g., "你妈的我怎么给你权限" / "how do I give you permission"), or when the assistant reports it cannot read a path such as `E:\Documents\webapp重构` in the current session.

## What to do
1. Do not ask the user to grant file or folder permissions — permissions are usually not the problem.
2. Check whether the target device is exposed as an operable device in the current session's device list.
3. If the device is missing (e.g., a device named `WDNMD` is not visible), explain that the cause is device visibility, not permissions.
4. Instruct the user to reconnect the current session from the client (on Windows, the XiaoBa client) and select the target device in the device picker.
5. Once the device appears in the session device list, the path can be read directly (e.g., `E:\Documents\webapp重构`).

## Boundaries
- Applies only when a new task matches this device-visibility troubleshooting pattern within the current session.
- Do not apply this pattern while the user is correcting or iterating on the task.
- Do not request, handle, or store credentials, verification codes, or permission grants.
- Device names and paths from the source episode (`WDNMD`, `E:\Documents\webapp重构`) are examples, not reusable defaults for other sessions or users.
- The episode evidences the troubleshooting instruction; actual file reads after reconnection are not independently verified, so do not promise outcomes beyond exposing the device in the session device list.
