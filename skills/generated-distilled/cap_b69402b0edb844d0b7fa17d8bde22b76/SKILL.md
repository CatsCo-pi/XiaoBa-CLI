---
name: "summarize-ai-request-logging-features"
description: "Briefly list and summarize the implemented AI request logging / observability features, including the reported open items, when the user asks for a simple feature recap."
user-invocable: true
x-xiaoba-capability-handle: "cap_b69402b0edb844d0b7fa17d8bde22b76"
x-xiaoba-transition-id: "transition-dd8e49f3-43c4-4d12-81b1-7af2f69978a5"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1150.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1150.jsonl#episode-episode:5:c75c2e35:settlement-2026-07-31T01:57:53.017Z"
---

# Summarize AI Request Logging Features

## Trigger
Apply when the user asks to briefly say or list what functionality has been implemented for the AI request logging / observability work (e.g., "简单说一下做了什么功能，简单list一下" — briefly say what was done and simply list it).

## Guidance
Respond with a concise numbered recap of the implemented feature areas, as reported in the episode:

1. Records cache hit, token usage, latency, and result for each AI request.
2. By default stores only metadata; desensitized body and context are collected only after the user explicitly opts in.
3. Filters internal fields such as hidden reasoning.
4. Records provider, model, request routing, and the retry process.
5. Distinguishes retry from fallback.
6. Saves locally and uploads to the cloud for centralized analysis.
7. Provides a query interface, statistics summary, and cache-rate analysis.
8. Supports data hashing, integrity verification, and TTL cleanup.

Always include the status caveat: the basic chain is connected, but center idempotency, cloud TTL, full routing identity, and final acceptance are still being finalized. Do not present those areas as complete or verified.

## Boundaries
- Use only for a recap/list request about this AI request logging feature set; do not generalize to arbitrary feature summaries of other systems or domains.
- The feature list is self-reported from a single turn and not independently verified; do not claim functional verification or extend to features beyond the list.
- Do not reuse this pattern while the user is correcting or iterating on the task.

## Evidence
- Completion: /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1150.jsonl#turn-3:assistant-response
- Settlement: /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1150.jsonl#episode-episode:5:c75c2e35:settlement-2026-07-31T01:57:53.017Z
