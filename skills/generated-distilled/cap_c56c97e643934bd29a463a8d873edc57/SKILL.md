---
name: "explain-accumulation-list-visibility"
description: "Explain why a list of Skills/artifacts appears to show no new accumulation by checking whether entries annotate addition time and source, while refusing to assert unverified update dates or cloud-side differences as fact."
user-invocable: true
x-xiaoba-capability-handle: "cap_c56c97e643934bd29a463a8d873edc57"
x-xiaoba-transition-id: "transition-cf66c6e1-8523-4503-99e8-ae540c63e128"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#episode-episode:2:af5df3ce:settlement-2026-07-31T04:06:58.590Z"
---

# Explain Accumulation List Visibility

## When to use
Use when the user asks why there seems to be no new accumulation (沉淀) in a list of Skills or accumulated artifacts — e.g., "为啥好像没有新的沉淀" — i.e., the user cannot see recent additions in a presented list.

## What to do
1. Treat the "no new accumulation" perception as potentially a list-presentation artifact before concluding that nothing new exists.
2. Check whether the presented list annotates each entry with its addition time (新增时间) and source (来源), or only shows names.
3. If the list only shows names, explain that the missing sense of "accumulation" is a presentation issue: without addition-time and source annotations, recent additions are not visible from names alone, even though they may exist.
4. Do not assert specific update dates, item batches, or cloud-side differences as verified facts unless independently verified. In the observed episode, the specific dates (July 28–29 generated-distilled updates; July 30 Tianyi Cloud Skill) were uncorroborated, and cloud-side differences were not verified because the relevant interface was unreachable — state that unverified status rather than presenting it as fact.
5. Do not reuse this pattern while the user is actively correcting or iterating on the same task.

## Boundaries
- Evidence comes from a single completed turn; applicability is narrow and limited to explaining perceived missing accumulation in a list of Skills/artifacts.
- This capability only explains and checks list presentation; it does not grant access to session logs or cloud interfaces referenced in prior context (local log paths do not imply read permission).
- Do not generalize this to arbitrary dashboards, arbitrary list analysis, or other domains without additional evidence.
