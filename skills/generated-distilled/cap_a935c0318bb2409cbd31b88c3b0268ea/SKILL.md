---
name: "deep-search-tooling-guidance"
description: "Guidance for designing or explaining a deep search capability as model plus registered tools (search, web reading, citation, budget control), with a skill that codifies the best-practice flow rather than acting as a separate model capability."
user-invocable: true
x-xiaoba-capability-handle: "cap_a935c0318bb2409cbd31b88c3b0268ea"
x-xiaoba-transition-id: "transition-2781ab4f-fa92-40af-92f6-11c8c1b71934"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1279.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1279.jsonl#episode-episode:6:5d55a3b6:settlement-2026-08-04T11:18:36.373Z"
---

# Deep Search Tooling Guidance

## When to use
Use when the user is designing or asking about a deep search capability — e.g., whether deep search is a separate model capability, whether a search tool alone enables deep search, or what a skill should provide for deep search.

## Guidance
- Frame deep search as an orchestration, not a distinct model capability: model + search + crawl + iterative judgment + evidence citation.
- A skill's role is to codify the best-practice flow into a repeatable process; do not treat the skill as adding a new model capability.
- The remaining gap for making deep search reliable by default is registering stable search, web reading, citation, and budget control as directly callable tools. Treat that tool registration as the actionable step, not the model itself.

## Boundaries
- This guidance comes from a single design discussion; no concrete tool implementation, registration mechanics, or budget-control details are evidenced here.
- Do not assert that these tools are already registered or that the capability is production-ready.
- Do not make comparisons to specific external systems (e.g., DeerFlow 2.0); that comparison is uncorroborated by the evidence.
- Do not apply this guidance while the user is correcting or iterating on a task; apply only to a new task matching the same capability.
