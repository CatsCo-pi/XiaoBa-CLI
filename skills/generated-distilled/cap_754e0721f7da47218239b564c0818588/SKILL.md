---
name: "explain-pr-rebase-status"
description: "Report and clarify a PR's rebase status and what a previously 'unhandled' request meant, distinguishing environmental test failures from genuine request failures without inheriting repository access or performing mutations."
user-invocable: true
x-xiaoba-capability-handle: "cap_754e0721f7da47218239b564c0818588"
x-xiaoba-transition-id: "transition-0c747ef2-adfb-489f-8f87-98d4c567ff76"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#episode-episode:3:5bbd6ac7:settlement-2026-08-06T06:32:19.535Z"
---

# Explain PR Rebase Status and Clarify Test-Failure Attribution

## Purpose
When the user asks about a previously reported "unhandled"/未能处理 request and whether a rebase was done (e.g., "[发言人: Lin] 你说的未能处理的是什么请求？rebase了吗？"), this skill guides a status-clarifying response: confirm the current PR rebase state and explain whether "couldn't be handled" meant a failed request or environmental test pollution.

## When to Use (Trigger)
- The user asks what a previously mentioned "unhandled" item was, and/or whether a rebase was completed.
- The task is to report and clarify PR status after a rebase: current commit, base branch, PR state, and whether approvals remain valid.

## Guidance
1. Identify the specific request/PR the user means before answering; if ambiguous, ask which request they refer to.
2. Report the current PR state from the authoritative repository state at execution time. Do not reuse episode-specific commit SHAs, base refs, or PR numbers as current defaults.
3. After a rebase, confirm: the current commit, the base branch it sits on, the PR state (e.g., Ready), and whether existing approvals remain valid after the rebase. If a force-push was required, note that it was done safely on the PR's own branch.
4. When the user asks what "未能处理" (couldn't be handled) meant, separate a **failed request** from a **test failure**:
   - Check whether the failing tests also fail on a clean baseline (e.g., main) under the same conditions.
   - If they do, attribute them to environmental pollution rather than to the change, and report the change-specific regression result separately.
5. Present test counts (number of failures, regression pass count) only as reported findings. If they are not independently verified in current logs, label them as reported rather than as verified fact.

## Boundaries
- This skill covers explaining/clarifying status only; it does not authorize performing rebases, force-pushes, or any repository mutation. Require current authorization and an available login state before any action.
- Only apply when the new task matches this same user-facing capability; do not reuse the pattern while the user is correcting or iterating on the task.
- Do not carry over episode-specific branches, commits, PR numbers, or test counts (e.g., 5 pollution failures, 134/134 regression) as reusable defaults.
- Derived from a single completed turn; may not generalize to other repositories or workflows.

## Evidence
- User intent: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#turn-2:user-intent"
- Assistant response (rebase + safe force-push done; PR #333 at commit ad09c97 based on main 7076886, marked Ready with approval valid; "未能处理" explained as 5 environment-pollution failures that also occur on main, PR regression 134/134 as reported): "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#turn-2:assistant-response"
- Settlement (delivery completed 2026-08-06T06:32:19.535Z without contradiction): "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#episode-episode:3:5bbd6ac7:settlement-2026-08-06T06:32:19.535Z"

## Verification
- The response resolves which request was "unhandled" and the rebase status, with any reported test results labeled by verification status (reported vs. verified).
- The episode settled without contradiction at 2026-08-06T06:32:19.535Z.
