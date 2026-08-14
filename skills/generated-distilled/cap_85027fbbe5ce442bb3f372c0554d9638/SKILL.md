---
name: "decide-push-suppression"
description: "Decide when to suppress a push notification per device/subscription, current topic, visibility, and focus, instead of a user-level visible-page flag, with suppression bound to the WebSocket connection's topicId and Push registration_id."
user-invocable: true
x-xiaoba-capability-handle: "cap_85027fbbe5ce442bb3f372c0554d9638"
x-xiaoba-transition-id: "transition-17f422a3-86cd-4c59-af3d-f5a4f614715c"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1050.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1050.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1050.jsonl#episode-episode:2:3587ca44:settlement-2026-08-03T07:52:28.112Z"
---

# Decide Push Suppression per Device, Topic, Visibility, and Focus

## When to use
Use when a task involves deciding whether a push notification should be suppressed or delivered for a device — for example, defining or correcting push suppression semantics in a chat/PWA push flow, or reviewing code that records a user-level visibility state to control pushes.

## Decision rule
Suppression must be evaluated per **device/subscription + current topic + visibility + focus**, never as a user-level "has a visible page" flag:

- Current device is in the foreground, focused, and viewing the session of the incoming message: **suppress** (do not push).
- A tab is open, but it shows a different session: **push**.
- A tab is visible, but the window is unfocused or has had no interaction for a long time: **push**.
- Another device is viewing the session: it must **not** affect whether this device receives the push.

Therefore "has a visible page" is not a valid user-level suppression condition, and recording only a user-level visible state cannot implement this semantics.

## Implementation direction
Bind the current `topicId` and the Push `registration_id` to the WebSocket connection. When sending, suppress only the device that is currently viewing that session; other devices still receive the push normally. The `registration_id` already exists in the system, so this does not require a new database migration.

## What the episode evidences
- In the observed episode, the added regression test covered: when the first unsubscribe attempt is blocked by another active tab, the pending-cleanup state is retained, the flow retries after 30 seconds, and the unsubscribe succeeds. Only `pwa-controller.test.jsx` was modified, and the reported frontend suite (51 files, 601 tests) passed.

## Boundaries
- The observed changes were reported as **not committed**; there is no evidence of a submitted PR, review, CI, or merge. Do not claim those outcomes.
- Do not inherit repository access, credentials, worktree state, or PR authority from this episode. Require explicit current authorization and an available login/worktree state before committing or opening a PR, and never handle verification codes or plaintext secrets.
- This skill covers push suppression decision semantics only. Do not extend it to arbitrary notification policies, other product domains, or non-push channels.
