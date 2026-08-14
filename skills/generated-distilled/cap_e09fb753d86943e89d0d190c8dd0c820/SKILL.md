---
name: "sync-worktree-revert-ui-preview"
description: "Sync a git worktree to the latest upstream/main, then revert a specified set of uncommitted UI preview changes (inline video preview, photo modal crop) while preserving other UI changes; inspect git status/diff first and verify with the actual test suite and production build results at execution time."
user-invocable: true
x-xiaoba-capability-handle: "cap_e09fb753d86943e89d0d190c8dd0c820"
x-xiaoba-transition-id: "transition-54dc262a-862a-49a0-95a5-60e1c3947582"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1163.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1163.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1163.jsonl#episode-episode:1:ab82d1b3:settlement-2026-07-31T02:16:04.280Z"
---

# Sync Worktree and Revert UI Preview Changes

## Purpose
Synchronize an existing git worktree with the latest `upstream/main`, then revert a specific set of uncommitted UI preview modifications (inline/embedded video preview and photo modal crop) while preserving all other UI changes, and verify the result with the project's test suite and production build.

## When to use
- The user explicitly asks to sync the worktree first, then revert the video and photo preview changes (e.g., "你先同步worktree，然后撤回这一个视频和照片预览的修改").
- The worktree already exists and has access to an `upstream` remote.

## Steps
1. Confirm the request scope: identify the exact uncommitted modifications the user wants reverted (in this pattern: embedded/inline video preview and photo modal crop changes). Ask for clarification if the scope is ambiguous.
2. Inspect the current git state before making any destructive change: run `git status` and review the diff so you know exactly which uncommitted files and hunks will be affected.
3. Sync the worktree to the latest `upstream/main` (fetch and update the worktree to the newest upstream/main commit).
4. Revert only the targeted modifications:
   - Inline/embedded video preview changes.
   - Photo modal (lightbox overlay) crop changes.
   - Leave all other unrelated UI changes intact; never discard files or hunks outside the confirmed scope.
5. Run the project's test suite and the production build, then report the actual results (test count/status and build status) as observed at execution time. Do not assume or promise any particular pass counts — any prior numbers (e.g., 99 tests passing in one episode) were self-reported and must be re-verified.
6. Report the outcome: the upstream/main commit the worktree was synced to (as observed at execution time), the scope of reverted changes, and the actual test/build results. Leave the changes uncommitted unless the user explicitly asks to commit or push.

## Boundaries
- Apply only to an explicit user request to sync the worktree and revert the specified preview changes; do not apply while the user is correcting or iterating on the task.
- Reverting uncommitted changes is irreversible for the targeted files: inspect `git status`/diff first to confirm the exact scope, and never discard unrelated uncommitted work.
- Do not commit or push to any remote unless the user explicitly asks.
- This skill assumes the worktree and its `upstream` remote are already available; it does not cover creating worktrees, configuring remotes, or authorizing repository access.
- This skill is based on a single completed episode; all reported outcomes (commit hashes, test/build results) were self-reported in that episode and must be re-verified at execution time.
