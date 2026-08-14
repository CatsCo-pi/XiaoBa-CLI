---
name: "relay-account-scheduling-analysis"
description: "Explain relay-platform (pptoken/newcli) account scheduling: which admin role can export account scheduling details, how account concurrency/rate/quota limits relate to session switching, and which metrics to monitor (account switching, queueing, retries, 502, cache hits)."
user-invocable: true
x-xiaoba-capability-handle: "cap_fc42c415ab9e4fbc91e4e7494903b164"
x-xiaoba-transition-id: "transition-6cf827ff-cc2d-4e54-8700-b8e53b0025b8"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-12:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#episode-episode:13:d982fe9f:settlement-2026-07-30T14:46:47.595Z"
---

# Relay Account Scheduling Analysis (pptoken/newcli)

## When to use
Use when the user asks about account/session scheduling on relay (中转) platforms, specifically:
- what "管理员" (administrator) means for exporting account scheduling details such as `account_id`, `selection_source`, `failed_account_ids`, `retry_count`, and upstream status codes;
- whether each account has a maximum concurrency (or rate/quota) limit;
- whether a new Session requires switching accounts, and whether management should move from account/agent level to session-level matching.

## Guidance (as observed in the completed episode)
- In this context, "管理员" means the pptoken/newcli administrators who can export account scheduling details. Bifrost only shows outer records unless the backend has forwarded (透传) the details — treat this visibility claim as environment-dependent and unverified.
- Accounts typically have concurrency, rate, and quota limits.
- A new Session does not necessarily require switching accounts. Prefer stable agent/key affinity; treat Session only as capacity sharding.
- Monitor account switching (换号), queueing, retries, HTTP 502 responses, and cache hits.

## Boundaries
- Applies only to the same user-facing capability: explaining/analyzing relay-account scheduling and its data-export and monitoring dimensions. Do not generalize to arbitrary platform, account, or credential operations.
- Do not claim or inherit pptoken/newcli admin access, export capability, or any credentials. Confirm current authorization before performing any export or privileged operation.
- The Bifrost/backend-transparency statement was not independently verified; verify actual platform behavior before relying on it.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
