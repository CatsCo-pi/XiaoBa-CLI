---
name: "check-pipeline-status"
description: "Answer brief status inquiries (e.g., 情况如何) about the data-distillation pipeline by reporting current run state, units processed, generated-distilled output, backlog counts, source pause state, and scheduler freshness from status data available at execution time."
user-invocable: true
x-xiaoba-capability-handle: "cap_6cea9008152345439316a6525f586700"
x-xiaoba-transition-id: "transition-0c58e4a8-f53a-4745-a31a-ad9c412a3a7f"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-5:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#episode-episode:5:6e0dd12e:settlement-2026-07-31T04:26:35.128Z"
---

# Check Pipeline Status

## Purpose
Answer brief status inquiries about the data-distillation pipeline (e.g., "情况如何" / "How is it going?") by reporting the current state of the pipeline and scheduler, based on status data available at execution time.

## Trigger
- The user asks a short status question about the pipeline, such as "情况如何" ("How is it going?").
- The task is a status inquiry, not a correction or iteration on an ongoing task.

## Behavior
When a status inquiry is received, report the following items, each read from the current authoritative status sources at execution time (never reuse counts or dates from past episodes):

1. Latest run state and number of units processed in the latest run (e.g., state `quiet`, 0 units processed).
2. Today's new items in `generated-distilled` and the date of the last produced output.
3. Current backlog counts, e.g., continuation-review backlog and operation reviews.
4. Whether external sources are paused.
5. Scheduler freshness: whether the next scheduled wake time has passed and whether the status file is still refreshing.

## Boundaries
- Do not hard-code counts, dates, or pause states from any single prior episode; they are momentary and were not independently corroborated. Report only what the current status data shows.
- Separate observed facts from inference. If the next scheduled wake time has passed and the status file stopped refreshing, state those observations, and present "the scheduler may be stopped or stuck" as a hypothesis, not a confirmed diagnosis.
- Operate only with currently available, authorized status data. Do not assume access to session logs, queue data, source controls, state files, or scheduler internals beyond what is available at execution time.
- Apply only to status inquiries; do not apply this pattern while the user is correcting or iterating on a task.
