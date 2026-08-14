---
name: "check-skill-availability"
description: "Answers whether a Skill exists for a given domain (e.g., managing Tianyi Cloud) by consulting the current Skill Registry at execution time and reporting the matching Skill's name, scope, and lookup time."
user-invocable: true
x-xiaoba-capability-handle: "cap_6cc79aa8d3cd4754a4a1c626f30e5796"
x-xiaoba-transition-id: "transition-b442a2de-239b-46ca-bd54-9a580332f812"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#episode-episode:1:dc884841:settlement-2026-08-04T13:12:24.800Z"
---

# Check Skill Availability

## When to use
Use when a user asks whether a Skill already exists for a given domain or topic — for example, "Do you already have a skill for managing Tianyi Cloud?" This is an inventory/availability question, not a request to execute the underlying domain work itself.

## Guidance
1. Identify the domain the user is asking about from the question (e.g., cloud resource management).
2. Consult the single authoritative Current Skill Registry at execution time rather than relying on memory of past episodes.
3. Verify each discovered Skill by checking its directory and active/enabled state before reporting it.
4. Respond with the matching Skill's name, the scope it covers, and the observation time of the registry lookup. If no active matching Skill exists, say so plainly rather than inventing one.
5. Never hard-code Skill names, counts, or scope claims from a past episode; the registry changes over time.

## Boundaries
- This capability only reports registry state. It does not inherit, grant, or require any cloud credentials, access, or permissions.
- Do not present an episode-specific Skill name as guaranteed current fact without a live registry check.
- Do not reuse this pattern while the user is correcting or iterating on a task.
