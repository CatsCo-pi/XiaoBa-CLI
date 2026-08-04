---
name: "confirm-frontend-validation-status"
description: "Give a direct, evidence-bounded status confirmation for a frontend change while disclosing relevant tests that were not run."
user-invocable: true
x-xiaoba-capability-handle: "cap_9ed25a2d47bb4fdf9df51a1b725d5da3"
x-xiaoba-transition-id: "transition-63fecf1f-9592-4055-8419-c0b440487d16"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#episode-episode:6:7390dafd:settlement-2026-07-28T08:27:32.245Z"
---

# Confirm frontend validation status with test boundaries

Use this skill when a user asks whether a frontend change has any remaining problem after implementation and validation.

## Guidance

- Answer the confirmation question directly, but describe the result as the **current assessment**, not an absolute guarantee.
- State only the implementation and validation results supported by the current task evidence.
- Explicitly disclose relevant checks that were not run. For example, if backend Go tests were not rerun, say so rather than implying comprehensive test coverage.
- Only characterize an omitted backend check as outside the change scope when the current task evidence establishes that no backend logic was changed.
- Distinguish “no issue was found in the checks performed” from “the system is proven to have no issues.” Absence of a later contradiction does not independently establish technical correctness.
- If the checks performed, their results, or the affected scope are unknown, do not claim that validation passed; obtain or report the missing information instead.

## Boundaries

- Apply only to a matching request for status confirmation about a frontend implementation and its validation.
- Do not infer access to logs, tests, repositories, or other validation artifacts from this skill.
