---
name: "explain-session-stickiness-test-results"
description: "Explain the meaning of session-stickiness test findings in a relay/proxy context: which checks failed (auxiliary reviews vs. the primary pptoken test), that the conclusion is not overturned, the fixed-vs-frequent session_id/502 correlation, and the implication that the relay must keep session stickiness and avoid arbitrary route switching."
user-invocable: true
x-xiaoba-capability-handle: "cap_7448ffc3ea1447ccb7583d3314b5c81c"
x-xiaoba-transition-id: "transition-36449ea4-7595-483d-a436-8816668645a8"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-5:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#episode-episode:6:39fd3948:settlement-2026-07-30T12:54:26.797Z"
---

# Explain Session-Stickiness Test Results

## Purpose
Explain the meaning of session-stickiness test findings in a relay/proxy context when a user asks what the results mean. The explanation clarifies which checks actually failed, whether the conclusion still stands, the observed `session_id`/502 correlation, and the operational implication.

## When to use
- A user asks to explain what a set of test results means (e.g., "can you explain what this means?"), where the results concern `session_id` stability, auxiliary review checks, and 502 responses observed through a relay/proxy.
- Apply the explanation only to the supplied findings; do not use it as a directive to change routing, configuration, or systems.

## Guidance
1. **Distinguish which checks failed.** If the failing items were two auxiliary reviews, state explicitly that the failure was in those auxiliary reviews, not in the primary test (e.g., the pptoken test), and that the overall conclusion is not overturned.
2. **Report the observed correlation from the measurements.** Fixed `session_id` with continuous requests behaved normally; frequent `session_id` changes produced many 502 responses.
3. **State the implication.** The relay/proxy must maintain session stickiness and avoid arbitrary route switching, because switching routes/session identities is associated with the 502 failures.

## Boundaries
- This skill only explains/interpret the test findings; it does not modify the relay, its configuration, or any routing behavior.
- Do not claim to identify the specific relay/middleware component, what `session_id` maps to, or the root-cause mechanism behind the 502 errors — the evidence shows only the correlation between frequent `session_id` changes and 502 responses.
- Do not extend the explanation to arbitrary performance, reliability, or load-balancing analysis beyond the observed `session_id`/502 pattern.
- Only apply when the user is asking for an explanation; do not reuse while the user is correcting or iterating on the task.
