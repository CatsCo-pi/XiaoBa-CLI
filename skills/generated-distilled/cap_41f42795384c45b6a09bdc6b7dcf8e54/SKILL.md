---
name: "cloud-aksk-monitoring-query"
description: "Query official cloud monitoring metrics via the provider API/CLI using current AK/SK authorization, and clearly separate what the API can complete (metrics and cloud resources) from what still requires a server deployment entry."
user-invocable: true
x-xiaoba-capability-handle: "cap_41f42795384c45b6a09bdc6b7dcf8e54"
x-xiaoba-transition-id: "transition-9ffa2baf-f1b5-4fce-abee-1646411a990a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#turn-3:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#episode-episode:4:f210cb97:settlement-2026-08-04T17:34:57.337Z"
---

# Cloud AK/SK Monitoring Query

## When to use
Use when a user asks whether existing cloud AK/SK (access key / secret key) credentials can complete a task directly through the cloud provider's API/CLI — typically to pull official monitoring or status data for cloud resources in a region, or to judge whether an API-only path is sufficient for the overall task.

## Input requirements
- Explicit current authorization to use AK/SK for the target cloud account/project, plus valid credentials and an available API state at execution time. Do not assume that credentials, access, or permissions from a prior episode carry over.
- Target region and resource identifiers (e.g., the instances whose metrics are needed).

## Operation guidance
1. Confirm credential validity and scope before any API call; never reuse episode credentials or inherit access.
2. Retrieve official monitoring metrics through the provider's API/CLI for the specified instances in the requested region. The episode indicates AK/SK via the provider API can fetch official monitoring data, but the bundle contains no measurement output corroborating any particular instance count or region check — confirm the actual returned metrics at execution time against the requested instances and region.
3. State the API boundary explicitly: the cloud API manages cloud resources and metrics and cannot replace server login, so it cannot deploy code to remote servers (e.g., a Philippines server) without a deployment entry.
4. When the real-time deployment entry is unavailable, deliver the full-state snapshot artifact first; the real-time version still requires restoring the deployment entry.

## Boundaries
- Single-episode evidence; may not generalize to other providers, regions, account types, or deployment workflows.
- The episode settled on absence of contradiction, not explicit user acceptance; its "verified metrics" wording is an uncorroborated assistant assertion and must not be cited as established fact.
- Does not cover server-level code deployment via API, arbitrary account access, or handling of credentials, verification codes, or secrets.
- Do not apply while the user is correcting or iterating on the same task.

## Verification
- At execution time, record the actual confirmation: credentials and authorization are current, and the returned metrics correspond to the exact instances and region requested.
- Confirm the response explicitly separates what the API completed (monitoring metrics / cloud resources) from what still requires a deployment entry (code deployment to servers).
- Do not rely on the episode's settlement (absence of contradiction) as proof that any prior check occurred; verification is whatever you observe during this execution.
