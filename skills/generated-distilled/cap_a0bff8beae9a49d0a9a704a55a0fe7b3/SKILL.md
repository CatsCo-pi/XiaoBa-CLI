---
name: "report-deployment-stuck-point"
description: "When the user asks where ongoing deployment progress is stuck (e.g., 卡哪里了), answer concisely by naming the blocked channel/point, the cause of the blockage, what is completed versus pending, and the next unblocking step — without inheriting credentials or access."
user-invocable: true
x-xiaoba-capability-handle: "cap_a0bff8beae9a49d0a9a704a55a0fe7b3"
x-xiaoba-transition-id: "transition-055d100b-79ad-44e2-bc44-c9d6a9f81ccf"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#episode-episode:1:0e76ead8:settlement-2026-08-07T07:29:52.727Z"
---

# Report Deployment Stuck Point

## When to use
Use when the user asks where current deployment or rollout progress is stuck (e.g., "卡哪里了", "where is it stuck", "what's blocking") and expects a concise status answer about the ongoing effort. Do not use this for general report/document writing or for unrelated troubleshooting tasks.

## What to do
Answer the "where is it stuck" question directly and concisely:

1. **Name the blocked point or channel** — identify the specific place where progress stopped (for example, the host operation channel on the named target server), rather than restating the whole plan.
2. **State the cause of the blockage** as currently evidenced — e.g., the previously used SSH credentials are no longer valid, or the cloud console is logged in but the remote terminal / cloud assistant channel is not yet connected.
3. **Separate completed items from pending items** — list what has already landed (e.g., static dashboard, full route document) versus what has not yet landed (e.g., real-time deployment, agent heartbeat, version collection).
4. **Name the next unblocking step** — the concrete action that would move the work forward (e.g., connect the cloud assistant channel or obtain a valid SSH key).

## Boundaries
- This skill only covers answering a status/blockage question; it does not extend to producing arbitrary reports, recaps, or documents.
- Do not claim working access, credentials, logins, or permissions that are not currently evidenced and authorized. Do not inherit the episode's SSH credentials, console login, or server access as reusable defaults.
- Do not perform credential, login, or remote-access operations based on this episode. Any such action requires current authorization and a verified login/credential state at execution time.
- Treat infrastructure assertions (credential validity, cloud assistant state, deployment landing status) as only as reliable as current verification; re-check before acting on them.
- Do not reuse this pattern while the user is correcting or iterating on the task; follow the correction instead.
- This skill is derived from a single completed episode and must stay bounded to this narrow status-reporting scenario.
