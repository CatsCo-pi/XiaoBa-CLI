---
name: "handle-background-subtask-results"
description: "Decide whether to reply to the user when background sub-agent results flow back: give a brief supplement if they complete a user-cared matter, skip when there is no added value, and never recite internal processes one by one."
user-invocable: true
x-xiaoba-capability-handle: "cap_996dfef3b3ed441c92537e3a8e3be8d1"
x-xiaoba-transition-id: "transition-43d29c13-7b38-4932-a9dc-7f1e64b077e6"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#episode-episode:3:bf9ee6ab:settlement-2026-08-07T08:09:07.994Z"
---

# Handle Background Sub-Task Result Flow-Back

## Trigger
A batch of background sub-agent completion results flows back to you (后台子任务批量回流), typically delivered as a batch summary plus the original results, and the user did not explicitly wait for these results but may need a brief supplementary reply.

## Decision rule
1. Judge whether to reply to the user at all.
2. If the results completed a background matter the user cares about, reply with a brief supplement — a short explanation of the outcome — and you may offer follow-up options (e.g., continue checking, merging, or adjusting) without reciting internal steps.
3. If the results add no new value to the user, you may choose not to reply.
4. Never recite internal processes one by one (不要逐条复述内部过程); keep any reply brief.

## Boundaries
- Applies only to similar batch flow-back scenarios for background sub-agent results.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- In the observed episode, the sub-agent reported reaching its turn budget and converging on partial information; this skill does not claim which choice was correct in that case — apply the decision rule to the current results.
- No access, credentials, or permissions for sub-agents or external tools are implied by this evidence.
