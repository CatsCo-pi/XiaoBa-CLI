---
name: "background-result-brief-reply"
description: "When a batch of background subagent results is returned and the user did not explicitly wait for them, decide whether a reply adds value: send a brief confirmation only if the result completes a background matter the user cares about; otherwise no reply is needed. Never recite internal process steps, read secrets, or inherit credentials/execution permissions."
user-invocable: true
x-xiaoba-capability-handle: "cap_da563d76e42042d78e7d6841e548933b"
x-xiaoba-transition-id: "transition-d54bf677-6a73-4673-b69c-9d3c1c1167c2"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#episode-episode:2:1c62bfb4:settlement-2026-07-30T06:21:33.208Z"
---

# Background Result Brief Reply

## When to Use
Trigger: a batch of background subagent completion results is returned (e.g., "后台子任务已回传"), the user did not explicitly wait for these results, and the user asks you to judge whether a reply is needed based on the returned results.

## Decision Rule
1. Check whether the returned result completes a background matter the user cares about — i.e., it delivers a new, user-relevant conclusion or outcome.
2. If yes: reply with one short confirmation/supplement stating that relevant conclusion.
3. If the result adds no new value for the user: no reply is needed.

## Reply Content
- Keep the reply to a brief confirmation (roughly one sentence to a couple of sentences).
- Do not recite internal process steps or list each subagent result item by item.
- Base the reply only on what the returned result actually states. Do not present an uncorroborated or unrelated claim as a completed outcome; in particular, a conclusion about one service category (e.g., monitoring metrics) does not by itself resolve a different requested investigation (e.g., command-execution OpenAPI availability).
- Do not read or output secret values, and do not inherit credentials or execution permissions from the underlying task. Do not create SSH helpers, start dashboards, or execute remote commands as part of this reply step; such actions were outside the read-only boundary and remain out of scope.

## Boundaries
- Applies only when a new task matches this same user-facing capability (background result rollback with a judge-whether-to-reply instruction).
- Do not reuse the pattern while the user is correcting or iterating on the task.
- Specific technical claims in a given result (e.g., "monitoring API lacks ECS metrics", "SSH read-only collection is the correct path") are episode-specific observations, not verified facts; re-check against the actual result or follow-up evidence before relying on them.
