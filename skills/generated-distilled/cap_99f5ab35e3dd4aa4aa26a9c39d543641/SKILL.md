---
name: "assess-cache-fix-claim"
description: "Assess whether a presented cache-fix claim (e.g., a session_id change in a gateway/proxy) actually fixes upstream prompt cache hits or is only a sticky-routing / account-scheduling fix, based on the presented review; require end-to-end cache-key test evidence and flag unconfirmed deployment facts."
user-invocable: true
x-xiaoba-capability-handle: "cap_99f5ab35e3dd4aa4aa26a9c39d543641"
x-xiaoba-transition-id: "transition-352b9221-1b5c-486d-8cdc-94c124bc71e4"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-9:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-9:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#episode-episode:10:dc725e4f:settlement-2026-07-30T13:48:46.163Z"
---

# Assess a Presented Cache-Fix Claim

## Purpose
When a review of cache-related commits in a gateway/proxy codebase claims that a change (for example a `session_id` change) fixes upstream prompt cache hits, give a bounded verdict on that claim: classify the change as a sticky-routing / account-scheduling fix versus an actual cache-key fix, state what test coverage would substantiate a cache fix, interpret any hit-rate numbers in the review correctly, and flag facts the available evidence cannot confirm.

## When to apply
Trigger: the user presents a review of cache-related commits — in the observed episode, a compressed sub-agent summary — and the task is to judge whether the claimed cache fix holds. Apply to the presented review; do not extend to performing a full independent code audit or to arbitrary code review.

## Input
- The presented review text. It may be a compressed summary; treat its contents as claims to be verified, not established facts. Available detail is limited to what the summary contains.
- The claimed goal of the change (cache-hit improvement vs. session stickiness / account scheduling).
- Any code paths, tests, or metrics the review cites, if accessible for re-verification.

## Assessment steps (verify at execution time; do not assume)
1. **Classify the change by where the value actually flows.** Check whether the changed value (e.g., `session_id`) reaches the upstream cache key (e.g., `prompt_cache_key`) on the forwarding path, or only participates in session-hash generation and account/session selection. If it only affects session/account selection, classify it as a sticky-routing / account-scheduling fix, not a cache fix. In the observed episode the presented review reported exactly that (`session_id` only affected account selection and was not written to the upstream `prompt_cache_key`); re-confirm this against the actual sources at execution time.
2. **Check what the tests actually assert.** Hash determinism, API-key isolation, or websocket session behavior do not by themselves demonstrate cache-hit improvement. Substantiation requires an end-to-end test asserting a stable upstream account and cache key for the same session and a materially higher `cached_tokens` (or equivalent) on a repeated request. The observed episode's review reported no such end-to-end coverage; verify this at execution time.
3. **Interpret hit-rate numbers carefully when the review includes them.** A segmented warm-up pattern (low cached ratio for the first several requests, then a jump) is partial warm-up, not a complete miss; separate failure rate (e.g., 502s) from success-request cache rate instead of treating errors as zero hits; and report session-rotation vs. fixed-session outcomes separately. The episode's numbers are example interpretations from one presented review, not reusable data.
4. **Flag unresolved facts.** If the live deployment commit cannot be confirmed from available evidence, state that it remains unconfirmed rather than asserting deployed behavior.

## Evidence boundary
The observed episode contains only the presented review text and a brief supplemental conclusion. It contains no code, tests, logs, or telemetry, so none of the technical conditions above are established facts from this episode; each must be re-verified against actual sources at execution time.

## Boundaries
- Applies only to assessing a presented cache-fix claim in a gateway prompt-cache context, bounded by the presented review. Do not extend to arbitrary code review, unrelated caching systems, or other domains.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
- Do not inherit repository access, credentials, or deployment state; confirm authorization and deployment status separately.
- Do not assert a commit fixed cache hits without end-to-end cache-key and `cached_tokens` evidence.

## Outcome
A brief verdict that classifies the change (sticky-routing / account-scheduling fix vs. actual cache fix), states what test coverage exists or is missing, interprets any hit-rate numbers in the presented review, and flags unconfirmed deployment facts. Report only outcomes substantiated by the presented result.
