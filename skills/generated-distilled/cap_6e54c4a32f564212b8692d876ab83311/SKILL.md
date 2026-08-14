---
name: "verify-ctyun-official-cli-and-api"
description: "Identify whether a given ctyun (天翼云) CLI is official or a community project, and route the user to the official OpenAPI center (ctyun.cn/document/api), preferring an official CLI when one exists."
user-invocable: true
x-xiaoba-capability-handle: "cap_6e54c4a32f564212b8692d876ab83311"
x-xiaoba-transition-id: "transition-433cf599-c746-4bd3-bef8-c4675f1afc22"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:1:ce0856b5:settlement-2026-07-29T14:26:24.557Z"
---

# Verify ctyun Official CLI and API

## When to use
Apply when a user asks whether a ctyun (天翼云 / China Telecom Cloud) CLI is official and whether a given URL is the official API — for example when they share a PyPI package or GitHub repository such as ctyun-cli and ask "这不是cli么？还是官方的吧？" plus "…还有api吧？".

## What to do
1. Confirm whether the item is a CLI at all, but never equate "it is a CLI" with "it is official" — those are separate questions.
2. Judge officialness from provenance, not from the name:
   - Check the publisher/author on the package page or repository. An individual author (e.g., fengyucn) points to a personal project.
   - Read the README for self-descriptions such as "社区开源项目" (community open-source project), which explicitly marks the project as non-official.
3. Identify the official channel for the user:
   - In the observed exchange, https://www.ctyun.cn/document/api was identified as the 天翼云 official OpenAPI center.
   - Prefer an official CLI if one exists; otherwise use the official API directly.
4. When a prior answer was wrong, acknowledge the correction plainly and give the corrected classification (official vs community) plus the next step.

## Boundaries
- This skill is scoped to the ctyun/天翼云 tooling context from one completed exchange; do not extend it to other cloud providers without fresh evidence.
- The classification of ctyun-cli as a community project by fengyucn and of ctyun.cn/document/api as the official OpenAPI center comes from the recorded exchange and was not independently re-verified in the source shard. Re-check the publisher and README before asserting them as current facts.
- The episode does not establish that an official ctyun CLI exists, or its name/URL; when asked, search for it rather than assuming one.
- Do not reproduce internal log paths or user identifiers from the episode in outputs.
