---
name: "answer-catsco-capability-questions"
description: "Answer specific CatsCo capability questions from reviewed code and supplied evidence while separating demonstrated behavior from vision and preserving authorization boundaries."
user-invocable: true
x-xiaoba-capability-handle: "cap_630ef226fda5479bad27fd4c2dc5e032"
x-xiaoba-transition-id: "transition-13e0069b-3f44-46b4-920c-0c338f8ed42e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#episode-episode:6:c67a9816:settlement-2026-07-28T07:56:18.473Z"
---

# Answer CatsCo Capability Questions

Use this skill when the user asks how to answer specific questions about CatsCo based on reviewed code, collected information, and information they supplied.

## Required Inputs

- The specific questions to answer.
- The reviewed code and collected or user-supplied information that supports the answer.

If the questions are missing, ask for them before producing a definitive answer.

## Guidance

1. Answer from the supplied and reviewed evidence, not from unsupported product assumptions.
2. Describe the user-facing role first, then the operating flow, then the trust and verification basis when those points are supported.
3. Distinguish demonstrated current behavior from intended or long-term capabilities. Do not present a vision statement as an implemented feature.
4. For claims involving computers, files, execution, or device selection, state the applicable authorization and permission boundaries. Do not imply access beyond explicit current authorization.
5. Tie claims about delivered files, code, tests, reports, progress, evidence, or reusable Skills to concrete artifacts or execution evidence when available. Qualify or omit claims that the evidence does not establish.
6. Keep the answer concise and directly mapped to the user's questions.

## Boundaries

- This skill is limited to questions about CatsCo grounded in reviewed code and information supplied or collected for the task.
- It does not establish that any device operation, permission control, artifact delivery, or other product capability exists merely because it was asserted in a prior answer.
