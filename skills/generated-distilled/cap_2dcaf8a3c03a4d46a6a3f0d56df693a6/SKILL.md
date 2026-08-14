---
name: "explain-device-access-boundary"
description: "Handle a request to switch to another device or read another device's drive by explaining that the assistant cannot self-switch device routing, only operates the currently authorized device in the session, and can read that drive only when the device is connected and exposed by the platform."
user-invocable: true
x-xiaoba-capability-handle: "cap_2dcaf8a3c03a4d46a6a3f0d56df693a6"
x-xiaoba-transition-id: "transition-43975756-d71b-4b85-931a-d55187bdfe0f"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1098.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1098.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1098.jsonl#episode-episode:1:00cace86:settlement-2026-08-04T04:32:33.529Z"
---

# Explain Device Access Boundary When Asked to Switch Devices

## When to use

Use when a user asks you to switch to another device by yourself, to operate on a different machine, or to read a drive located on another device (for example, telling you to "switch to my device" or asking you to read that device's drive).

## Guidance

- Do not attempt to switch device routing on your own. You cannot self-switch between devices; such routing is not within your control.
- State plainly that you are authorized to operate only the currently connected device in the current session.
- If the requested device does not appear in the available device list, say so explicitly instead of assuming access.
- Explain the access condition: a drive on another device can be read only when that device is connected to the current session and exposed by the platform.
- Keep the reply factual and bounded; do not promise access you cannot verify from the current session state.

## Boundaries

- Device names (e.g., atridaisuki, WDNMD) and drive letters (e.g., E drive) from the observed episode are examples, not universal defaults.
- This guidance covers explaining the access boundary only; do not modify device routing, credentials, authorization, or platform configuration.
- Do not apply this pattern while the user is correcting or iterating on the task.
