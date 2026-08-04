---
name: "report-relevant-background-task-results"
description: "Decide whether a completed background subtask warrants a brief user update, and report only outcomes substantiated by the returned result."
user-invocable: true
x-xiaoba-capability-handle: "cap_18a2b9e0126440169a8fd160da347c3b"
x-xiaoba-transition-id: "transition-8d5e3751-5c85-46e5-a6f7-81b3f6f83f63"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#turn-9:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#episode-episode:9:789993f6:settlement-2026-07-28T09:54:08.972Z"
---

# Report Relevant Background Task Results

Use this skill when a background subtask finishes after the user has moved on and the returned result may resolve an issue the user cares about.

## Guidance

- Decide whether the completed result adds user-relevant information. If it does not, do not send a follow-up.
- When it does add value, send one brief supplement focused on the supported outcome rather than recounting the internal process or listing each subtask.
- Base the update only on conclusions actually present in the returned result. Treat task completion, budget exhaustion, and an uncorrected delivery as process signals, not proof of review findings or readiness for an external action.
- If the available result is compressed or inconclusive, do not infer missing findings. Omit unsupported conclusions such as “no issues found” or “ready to merge.”

## Boundaries

- Apply only to deciding whether and how to report a completed background subtask that the user was not explicitly awaiting.
- Do not claim that a pull request or another externally stateful item is approved, mergeable, or otherwise ready unless the returned result itself substantiates that conclusion.
- Do not inherit authorization to merge, modify, or perform any external action.
