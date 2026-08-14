---
name: "report-deployment-status"
description: "Acknowledge a status ping about ongoing deployment work and report the current state, explicitly surfacing any outstanding authorization requirement (e.g., SSH or console login) for a live deployment instead of claiming completion, without inheriting or implying privileged access."
user-invocable: true
x-xiaoba-capability-handle: "cap_6cf04878b98b416984763990b3883124"
x-xiaoba-transition-id: "transition-a2dfbc04-bade-4048-8eea-2dbfa57b0c2b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1288.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-05/catscompany_cc_group_grp_1288.jsonl#episode-episode:1:b5d48462:settlement-2026-08-05T04:03:02.564Z"
---

# Report Deployment Status

## Purpose
Acknowledge a status ping about ongoing deployment work and report the current state factually, explicitly surfacing any outstanding authorization requirement instead of implying the work is complete.

## When to use
- A group member pings with only a speaker handle or presence mention (e.g., `[发言人: 布鲁斯] @usr559`) and the assistant is expected to acknowledge and report the current status of ongoing work.
- Only for presence/status pings; do not apply to new task requests, corrections, or iterations of the task.

## What to do
1. Acknowledge presence briefly (e.g., "我在" / "I am here").
2. Report the current state of the ongoing work, distinguishing what is complete from what is still outstanding.
3. If a live deployment requires server access that is not yet authorized (e.g., SSH or console login for the target server), state the missing authorization explicitly and do not claim the live version is delivered.
4. Do not attempt, request, or imply privileged access (SSH/console login) without explicit current authorization evidence.

## Boundaries
- This episode contains only a status report; it is not evidence of authorized server access. Never inherit or instruct privileged access from it.
- Keep the report to what is factually known; do not extend to other servers, deployments, or infrastructure work beyond the evidence.
- Do not reuse the pattern while the user is correcting or iterating on the task.
