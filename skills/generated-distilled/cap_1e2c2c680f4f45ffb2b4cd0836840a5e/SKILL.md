---
name: "triage-background-task-results"
description: "Decide whether an unsolicited completed background sub-agent result warrants a brief user-facing update, and avoid responding when it adds no supported value."
user-invocable: true
x-xiaoba-capability-handle: "cap_1e2c2c680f4f45ffb2b4cd0836840a5e"
x-xiaoba-transition-id: "transition-0f25266e-6091-460f-95d5-cf6df0b19015"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#episode-episode:5:31bc669e:settlement-2026-07-28T08:16:01.879Z"
---

# Triage Background Task Results

Use this skill when completed background sub-agent results arrive after the user has not explicitly waited for them.

## Guidance

1. Assess only the returned result content for a substantive conclusion that is relevant to the user's original concern.
2. If the result adds a useful conclusion, provide one brief user-facing supplement focused on that conclusion.
3. If the result adds no new value, do not send an update; when a response is required, state briefly that there is no new conclusion to add.
4. Do not recount internal execution steps, task identifiers, budgets, or the batch result item by item.
5. Treat a compressed or incomplete result as insufficient support for claims about findings that are not present. Do not infer that a review found defects, recommendations, or approval merely because the background task completed.

## Boundaries

- Apply this only to unsolicited returns from completed background sub-agent work, not while the user is correcting or iterating on the task.
- Do not assume access to tools, files, or omitted sub-agent details.
- Do not generalize a status update into a broader reporting workflow.
