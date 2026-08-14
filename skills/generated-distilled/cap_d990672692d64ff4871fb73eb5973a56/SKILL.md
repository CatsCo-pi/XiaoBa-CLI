---
name: "require-loop-execute-attempt-contract-before-pr"
description: "Gate push and PR-creation deliveries in Loop Controller–managed repositories on the presence of a complete execute_attempt work contract (LOOP_WORKTREE_CONTRACT_V1, workspaceLease, targetTopicId); when the contract is absent, make no changes and report the missing fields."
user-invocable: true
x-xiaoba-capability-handle: "cap_d990672692d64ff4871fb73eb5973a56"
x-xiaoba-transition-id: "transition-bb0ea60d-7111-46d3-8053-dbe3055e2024"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-10/catscompany_cc_group_grp_1456.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-10/catscompany_cc_group_grp_1456.jsonl#episode-episode:4:712c08ea:settlement-2026-08-10T14:20:35.003Z"
---

# Require Loop Execute-Attempt Contract Before PR

## When to use
Use this guidance when a Loop Controller message asks you to continue an ongoing task and complete a mechanical delivery — such as opening a pull request or pushing a branch — in a Loop-managed repository, and the incoming message is a resume/continuation capsule rather than a full work contract.

## What to check first
Before any commit, push, or PR creation in this context:
1. Confirm the current message contains an explicit `execute_attempt` work contract.
2. Verify the contract fields that establish worktree and event ownership are present, including at minimum `LOOP_WORKTREE_CONTRACT_V1`, `workspaceLease`, and `targetTopicId`.
3. Confirm the repository, source branch, and target/base branch are named in the message.

## Decision rule
- If the `execute_attempt` work contract is absent or incomplete: do not modify, commit, push, or create a PR this turn. Do not assume authorization from a prior turn carries over to this one. State explicitly which contract fields are missing and report that no delivery was made this turn.
- Only when the complete `execute_attempt` contract is present may the requested mechanical delivery proceed, and only within the repository/branch/topic scope stated in that contract.

## Boundaries
- This guidance does not grant repository access, credentials, push rights, or PR permissions; it only gates externally stateful work on an explicit work contract.
- Do not assert whether a PR exists or was previously created; rely on current, verifiable repository state at execution time, not on this episode.
- Do not apply this pattern while the user is correcting or iterating on the same task in the same conversation.
- The underlying episode completed no delivery, so treat this as a verification gate and reporting rule, not as a description of PR-creation mechanics.
