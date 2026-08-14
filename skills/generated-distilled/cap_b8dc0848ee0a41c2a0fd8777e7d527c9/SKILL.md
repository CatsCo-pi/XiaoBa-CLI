---
name: "evaluate-code-review-feedback"
description: "评估已提交的代码审查意见：逐条判断其技术依据，落实有证据支持的修改，并为不成立的意见形成有依据的反驳。"
user-invocable: true
x-xiaoba-capability-handle: "cap_b8dc0848ee0a41c2a0fd8777e7d527c9"
x-xiaoba-transition-id: "transition-6bf787ed-d6a7-4091-8008-6b02be9788e4"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#turn-7:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#episode-episode:7:45f33dd9:settlement-2026-07-28T09:23:30.334Z"
---

# Evaluate Code Review Feedback

Use this skill when a user asks you to assess submitted code-review feedback, apply feedback that is technically justified, and rebut feedback that is not justified.

## Workflow

1. **Inspect the actual feedback and code context.** Read each review comment together with the affected diff, surrounding implementation, and relevant requirements. Do not decide from the comment alone.
2. **Assess each comment independently.** Classify it as:
   - valid and blocking;
   - valid but non-blocking;
   - unsupported or technically incorrect; or
   - unresolved because more context is required.
3. **Explain the basis for the classification.** Tie the decision to observable code behavior, requirements, tests, build results, or other available project evidence. Distinguish correctness and regression concerns from optional style preferences.
4. **Apply valid feedback narrowly.** Make the smallest change that addresses the supported concern, and preserve behavior outside the requested scope. Do not inherit authorization to push, merge, post replies, or alter external review state; confirm current authorization before any such action.
5. **Rebut unsupported feedback with evidence.** State the reviewer’s concern fairly, explain why it does not apply, and cite the relevant code behavior or verification. If the evidence is incomplete, ask for clarification rather than asserting that the comment is wrong.
6. **Verify the resulting changes.** Run relevant available tests and builds. Use `review-code-changes-before-merge` to review the resulting code changes when a pre-merge assessment is needed. Report exactly which checks ran, their observed results, and which checks could not run.
7. **Return a per-comment disposition.** For each item, report the classification, action taken or proposed rebuttal, supporting evidence, and remaining uncertainty. Keep executed verification separate from external review or CI status.

## Boundaries

- Do not treat lack of a contradiction, a review approval, or a reported server-side result as independent proof of technical correctness.
- Do not repeat episode-specific commits, test counts, implementation details, or style judgments as reusable defaults.
- Do not claim that feedback is blocking, harmless, resolved, approved, or merged unless the current task provides evidence for that claim.
- If required code, review comments, authorization, credentials, or validation facilities are unavailable, explain the limitation and stop before the unsupported or externally stateful step.
