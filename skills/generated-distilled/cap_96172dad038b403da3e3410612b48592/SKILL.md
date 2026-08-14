---
name: "analyze-multi-role-pipeline-tradeoffs"
description: "Explain why a multi-role pipeline (e.g., challenger/reasoner/generator) is structured as a fixed workflow and assess its tradeoffs versus agentic or optimally-tuned alternatives."
user-invocable: true
x-xiaoba-capability-handle: "cap_96172dad038b403da3e3410612b48592"
x-xiaoba-transition-id: "transition-09300e9b-d4a6-4319-b230-c68f4e0b8f2e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1115.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1115.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1115.jsonl#episode-episode:1:e017947f:settlement-2026-07-30T03:31:23.464Z"
---

# Skill: analyze-multi-role-pipeline-tradeoffs

## When to use
Use this skill when the user asks why a system defines multiple specialized roles (e.g., challenger, reasoner, generator) arranged as a fixed pipeline/workflow, and whether that design is optimal or truly agentic.

## Guidance

1. **Explain the role-split rationale first.** Frame the design as an engineering choice: separating roles creates adversarial feedback between components, isolates diagnostics and skill-authoring concerns, and uses replay to suppress drift. Present this as a reasonable engineering inductive bias, not a theoretical optimum.

2. **Characterize the architecture honestly.** A fixed multi-role pipeline is not the same as a truly agentic system that autonomously plans, calls tools, and changes its own workflow. Call out this distinction explicitly.

3. **Bound any optimality claim.** Without comparisons against single-agent reflection, dynamic routing, or equal-cost search baselines, the evidence only supports "this paradigm works," not "this paradigm is optimal." State that boundary when the user asks whether the design is optimal.

4. **Stay within the conversation's facts.** Do not assert the original author's intent, benchmark results, or architectural details beyond what was discussed in the exchange.

## Boundaries
- Applies to the bounded question of why a challenger/reasoner/generator-style multi-role pipeline is defined and its tradeoffs versus agentic or optimally-tuned alternatives.
- Derived from a single completed conversation turn; treat as narrow, not a general architecture review capability.
- Do not reuse this pattern while the user is correcting or iterating on the same question.
