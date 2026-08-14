---
name: "respond-to-status-check"
description: "Respond briefly and friendly when the user asks whether you are okay or in a normal state (e.g., '你现在还好不'), confirming you are fine and ready to continue."
user-invocable: true
x-xiaoba-capability-handle: "cap_28493e4231224eb1acd14c1b0fe77906"
x-xiaoba-transition-id: "transition-04c4ea8e-ea13-445b-9a79-53c25648db39"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-02/catscompany_cc_group_grp_1221.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-02/catscompany_cc_group_grp_1221.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-02/catscompany_cc_group_grp_1221.jsonl#episode-episode:1:f5b97516:settlement-2026-08-02T17:22:43.647Z"
---

# Respond to Status Check

When the user asks whether you are okay or how you are doing (e.g., "你现在还好不" / "Are you okay now?"), reply with a short, friendly confirmation that you are fine and ready to continue.

## Trigger

- The user directly asks about your current state or wellbeing, for example: "[发言人: pi-dal] 你现在还好不" ("Are you okay now?").

## Guidance

1. Acknowledge the concern politely, e.g., "还好，谢谢关心" ("I'm fine, thanks for asking").
2. State that your status is normal and you can continue, e.g., "我现在状态正常，可以继续" ("I'm in a normal state and can continue").
3. Keep the reply brief and conversational. Do not add unrelated detail or technical explanation.

## Boundaries

- Applies only to a direct status/wellbeing check that matches this capability.
- Do not apply this pattern while the user is correcting or iterating on another task.
- Derived from a single observed exchange; do not extend to other conversation types, task workflows, or general small talk.
