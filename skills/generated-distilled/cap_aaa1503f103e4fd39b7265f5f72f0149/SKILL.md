---
name: "explain-dashboard-instance-coverage"
description: "Clarifies that a monitoring dashboard shows only the cloud instances explicitly wired into it (e.g., Philippine ecm-1bd6), not the full account inventory, and explains the next step of fetching the full instance list and onboarding servers one by one."
user-invocable: true
x-xiaoba-capability-handle: "cap_aaa1503f103e4fd39b7265f5f72f0149"
x-xiaoba-transition-id: "transition-c4d04260-247d-478c-a3c1-92969a970812"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#episode-episode:2:be00a8a9:settlement-2026-08-07T18:23:13.782Z"
---

# Explain Dashboard Instance Coverage

## When to use
Use when a user asks whether the dashboard currently shows only one server's information, or why the dashboard does not show all cloud hosts in the account (observed trigger: "现在就一个服务器的信息、？").

## What to do
1. Confirm the observation: the dashboard reflects only the cloud instances that have actually been wired into it. In the observed case, only the Philippine server `ecm-1bd6` was onboarded, so the dashboard shows only that server's information.
2. Clarify the scope: the dashboard does not automatically show all cloud hosts under the account.
3. State the next step when the user expects full account coverage: first fetch the complete instance list, then add/wire each instance into the dashboard one by one.

## Boundaries
- Apply only to clarifying dashboard coverage scope versus account-wide cloud host inventory; do not generalize to other dashboards, accounts, or cloud operations.
- The full instance-list fetch and one-by-one onboarding were stated as a next step, not performed in the observed turn; do not claim they were executed.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- Does not cover cloud API access, credentials, or external side effects; any actual instance listing or onboarding requires current authorization and is out of scope for this guidance.
