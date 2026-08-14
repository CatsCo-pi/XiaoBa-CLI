---
name: "investigate-recent-commit-preview-change"
description: "Investigate recent commits (last day) when a user reports that video/photo preview behavior changed, to identify the responsible change, surface unmerged fixes, and report branch/worktree sync state."
user-invocable: true
x-xiaoba-capability-handle: "cap_6c806954b7d444a4b59995d539696f3b"
x-xiaoba-transition-id: "transition-1cc93e1b-28de-47b0-8706-13295f2b26aa"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1163.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1163.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1163.jsonl#episode-episode:2:40167fe9:settlement-2026-07-30T17:44:50.848Z"
---

# Investigate Recent Commit Preview Change

## When to use
Use when a user reports that video/photo preview behavior "looks different than before" and asks you to inspect recent commits (typically the last day) to find out what changed. Do not apply this pattern while the user is still correcting or iterating on the same task.

## Prerequisites
- Explicit current authorization to inspect the repository, and an available repository state (current worktree/branch and configured remotes). Do not inherit access, credentials, or permissions from any prior session.
- Read access to repository history (e.g., `git log`). Do not fetch, switch branches, cherry-pick, or modify the worktree unless the user explicitly authorizes those operations.

## Procedure
1. Confirm which repository/worktree is in question and note the current branch plus its configured upstream/remote for later sync checks.
2. Inspect commits from the most recent day, focusing on changes that touch media-preview code paths (video, image, thumbnail, modal, overlay, layout).
3. Identify the commit(s) responsible for the visible preview change and describe the behavior change they introduce (e.g., video now plays in a modal opened from a thumbnail; image modal layout/clipping affected).
4. Separate changes already merged into the mainline from fixes that exist in history but are not yet merged.
5. Measure the current branch/worktree synchronization relative to its upstream at execution time (e.g., how many commits behind origin/main or upstream/main). Do not hard-code divergence counts from prior runs.
6. Report: the responsible commit(s) and their effect on previews, any pending unmerged fixes, and the branch/worktree sync state.
7. If remediation is requested, recommend a safe order (e.g., synchronize with upstream first, then port pending fixes, then unify preview behavior) and present it as a proposal that requires explicit authorization before any fetch, merge, or cherry-pick is performed.

## Verification
- The user accepts the explanation; settlement without a contradiction signal is not proof that the technical diagnosis is correct.
- Re-verify every technical claim (commit hashes, clipping cause, divergence counts) against actual git history at execution time rather than repeating prior conclusions.

## Boundaries
- Specific commit hashes, the content-visibility clipping diagnosis, and branch-divergence counts from the originating episode are uncorroborated by repository history in the available evidence and must not be stated as established facts.
- This skill covers investigation and reporting only; repository mutations require separate, explicit authorization.
