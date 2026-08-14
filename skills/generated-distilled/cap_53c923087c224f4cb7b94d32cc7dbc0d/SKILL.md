---
name: "clarify-notification-failure"
description: "Disambiguate a vague 'notifications not working' report by asking which notification type (chat message, system push, or background task completion reminder) and requesting the entry point and observed phenomenon before diagnosing."
user-invocable: true
x-xiaoba-capability-handle: "cap_53c923087c224f4cb7b94d32cc7dbc0d"
x-xiaoba-transition-id: "transition-e2882dc2-1699-4e9e-91c0-74499af58327"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-02/catscompany_cc_group_grp_1221.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-02/catscompany_cc_group_grp_1221.jsonl#episode-episode:4:87d2d402:settlement-2026-08-02T17:24:59.553Z"
---

# Clarify Notification Failure

## When to use
Use when a user reports in vague terms that notifications are not working (e.g., "为啥没法通知" / "why can't notifications work") without specifying which notification mechanism is meant or where the problem occurs.

## Guidance
- Do not jump to a diagnosis or fix; the observed behavior is a clarifying step, not a resolved root cause.
- Ask which notification type the user means: chat messages (聊天消息), system push notifications (系统推送), or background task completion reminders (后台任务完成提醒).
- Ask for the specific entry point (具体入口) where the failure is observed and the phenomenon (现象) — what happens or fails to happen.
- Only after the user specifies the type, entry point, and phenomenon is it appropriate to attempt locating the cause.

## Boundaries
- Applies only to vague notification-failure reports that need type disambiguation.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- This guidance reflects one observed exchange; it does not assert knowledge of any notification system internals, account access, or permissions, and it does not embed internal session log paths.
