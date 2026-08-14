---
name: "verify-production-cache-hit-rate"
description: "Verify and report on production cache hit-rate statistics: separate success rate, request hit rate, and token hit rate; count 502 availability failures separately from cache misses; and assess cache capability from the success-request cache ratio."
user-invocable: true
x-xiaoba-capability-handle: "cap_dcec2387c5e042bb9368d75de624f56a"
x-xiaoba-transition-id: "transition-eb6c575a-3c90-40f4-9f83-d4bcacc2f948"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-10:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#episode-episode:11:6dbcc010:settlement-2026-07-30T13:48:59.628Z"
---

# Verify Production Cache Hit-Rate

## Purpose
Verify and report on production cache hit-rate statistics for a gateway/service, distinguishing genuine cache misses from availability failures, and assess whether cache capability is normal.

## When to use
- A task asks to verify or check the source of a reported low production cache hit rate.
- You must determine whether a low "hit rate" reflects a real cache problem or an artifact of how metrics are classified and counted.
- A completed background sub-agent has delivered a verification result and a brief, evidence-supported production note is warranted.

## Input requirements
- Access to the relevant metric data (success rate, request hit rate, token hit rate) and the raw evidence files and source code involved in the verification (e.g., cache matrix/interleaved request logs, gateway scheduling and usage-accounting code).
- Require explicit current authorization and an available login state for any production or account access; do not inherit access, credentials, or permissions from this or any prior episode.

## Procedure
1. Separate the statistics: success rate, request hit rate, and token hit rate. Do not collapse them into a single "hit rate" number.
2. Count 502s (availability failures) separately from cache misses. An availability failure must not be classified as a cache miss; otherwise bad-account 502s amplify the apparent miss count and can make a normal cache look broken.
3. Check the token denominator in the usage-accounting code. If total input is reduced by cache read/write tokens before storing InputTokens, the correct denominator is the sum of the three components (input + cache read + cache write), not the remainder alone.
4. Assess cache capability from the success-request cache ratio. In the evidenced episode, ratios of roughly 81.2%–87.4% across session configurations indicated normal cache capability, with the low apparent hit rate driven mainly by 502s from bad accounts. Treat these figures as episode-specific findings, not a universal threshold.
5. When more detail is needed, first inspect the sub-agent result, then re-read the specific files or a smaller scope as required; do not skip decompression of compressed data.
6. If probe/test scripts contain plaintext credentials, do not externalize them; explicitly recommend cleaning and rotating the credentials.

## Boundaries
- Apply only to cache hit-rate verification within the evidenced scope; do not extend to arbitrary performance, availability, or domain analysis.
- Do not inherit production access or credentials. Privileged or external-subject work requires explicit current authorization and available credentials/login state.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
