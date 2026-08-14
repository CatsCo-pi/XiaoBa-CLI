---
name: "explain-model-route-failures"
description: "Explains in plain terms why a model request failed across primary and fallback routes (HTTP 403, rate limiting, quota, capacity), how the client handling categorized and surfaced those failures, and the ideal continuation at the production intermediary layer."
user-invocable: true
x-xiaoba-capability-handle: "cap_507b4235a513446d98867af8dafd3b18"
x-xiaoba-transition-id: "transition-beec0778-4607-4b01-8cd3-f7d6a98e0ba7"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1149.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1149.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1149.jsonl#episode-episode:1:9567b319:settlement-2026-07-31T01:42:08.028Z"
---

# Explain Model Request Route Failures

## When to use
Use when asked to explain, in simple terms, why a model request failed across primary and fallback routes, how the failure was handled, and what the ideal handling would be if work continued. Do not reuse this pattern while the user is still correcting or iterating on the task.

## Explanation structure
1. **State plainly what the primary failure means.** The primary route returned HTTP 403, meaning the current model request was rejected. The specific cause cannot be determined from the available evidence — permissions, quota, risk controls, or route configuration are all possible alternatives; do not claim a single confirmed cause.
2. **Describe the fallback outcome.** Fallback routes were attempted but failed due to rate limiting, insufficient capacity, or cooldown, so all attempts ultimately failed.
3. **Explain why the user saw only "try again."** The client collapsed the distinct failure causes into one generic message, hiding the real failure from the user.
4. **Describe the client-side handling from this episode.** Preserve distinct categories (403, 429, quota exhaustion, route exhaustion), record request identifiers and attempt counts, avoid meaningless retries, and show more accurate, de-identified user-facing messages.
5. **Describe the ideal continuation (proposed direction, not an executed change).** Work at the production intermediary layer: confirm the actual route and version, retain each attempt's status code, error body, request identifier, and switching reason; distinguish permission, billing, throttling, and capacity problems; add monitoring, alerting, and health checks — so the next failure identifies which route and why, instead of a generic message.

## Boundaries
- Keep a plain-language tone; the trigger is a request for a simple explanation, not a deep-dive implementation.
- Do not claim to know which condition caused the 403; the evidence leaves permission, quota, risk control, and route configuration as alternatives.
- Do not expose raw diagnostics (error bodies, request identifiers, route details, switching reasons) in user-facing messages; those are internal retention items, and this skill does not establish authorization to disclose them.
- Do not claim that the intermediary-layer work (route confirmation, monitoring, alerting, health checks) was performed; it is what would be ideal if work continues.
- This skill reflects one observed episode and may not generalize beyond model-request route-failure explanation and the handling described here.
