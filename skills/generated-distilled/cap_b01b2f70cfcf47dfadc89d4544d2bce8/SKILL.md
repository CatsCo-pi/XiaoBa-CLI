---
name: "summarize-review-feedback"
description: "Summarize multi-reviewer feedback on a report: count only reviews with substantive content, report the findings the valid reviews agree on, and highlight the most critical actionable feedback with its concrete specifics."
user-invocable: true
x-xiaoba-capability-handle: "cap_b01b2f70cfcf47dfadc89d4544d2bce8"
x-xiaoba-transition-id: "transition-ef392356-2c92-404b-8c34-2f32df770a93"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-13/catscompany_cc_group_grp_1160.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-13/catscompany_cc_group_grp_1160.jsonl#episode-episode:2:a59eed51:settlement-2026-08-13T07:01:08.985Z"
---

# Summarize Report Review Feedback

## When to use
Use when asked whether you have seen, or to summarize, the review feedback on a report or document that was evaluated by multiple reviewers (for example: "Have you seen the feedback on the self-iteration report?").

## What to do
- When summarizing feedback from multiple reviewers, count only reviews that contain substantive content. Exclude any review that has no substantive body text from the conclusions.
- Report the findings that the valid reviews consistently agree on (e.g., all valid reviews pointing to the same gap: currently only a concept demonstration, with insufficient data and model evidence).
- Call out the single most critical actionable feedback explicitly, and preserve its concrete specifics rather than flattening them.
- Keep the specific requirements named in the key feedback, for example: build traceable simulated data based on the existing sensors and interfaces, covering measurement points, sampling, operating conditions, waveforms, spectrum, fault injection, maintenance records, and acceptance criteria, instead of using hardcoded numbers in the page.

## Boundaries
- This guidance is derived from a single observed exchange and may not generalize beyond summarizing review feedback.
- Do not reuse this pattern while the user is still correcting or iterating on the same task.
- Do not assume access to the underlying report, sensors, interfaces, or data mentioned in the feedback; summarize only what the feedback states.
