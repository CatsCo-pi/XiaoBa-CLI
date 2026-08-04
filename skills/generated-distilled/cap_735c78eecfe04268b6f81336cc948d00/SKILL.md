---
name: "report-homepage-implementation-progress"
description: "Provide concise, evidence-bounded status updates for ongoing homepage implementation, clearly separating completed work, work in progress, and checks not yet verified."
user-invocable: true
x-xiaoba-capability-handle: "cap_735c78eecfe04268b6f81336cc948d00"
x-xiaoba-transition-id: "transition-90640e1b-3248-433a-b1ce-4b59c7f22699"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#episode-episode:1:c21926b1:settlement-2026-07-28T10:16:16.749Z"
---

# Report Homepage Implementation Progress

Use this skill when a user asks what stage an ongoing homepage implementation has reached.

## Guidance

- Reply with a concise status update organized by state.
- State completed work first, but only when the current task record supports completion.
- State work still underway separately, using explicit in-progress language.
- Mention the concrete homepage areas relevant to the current task—for example, content, structure, narrative, visual styling, build checks, or desktop and mobile checks—rather than giving a vague percentage.
- Distinguish implementation progress from verification. Do not say that a build or device check passed when the available status only says it is underway.
- Do not infer later completion from an earlier progress report or from the absence of a correction.

## Response Pattern

1. **Completed:** Briefly identify supported completed changes.
2. **In progress:** Briefly identify the work currently being finished or checked.
3. **Unverified:** If relevant, make clear which build or device-validation results are not yet available.

Keep the update direct and avoid exposing internal logs, paths, or unsupported implementation details.
