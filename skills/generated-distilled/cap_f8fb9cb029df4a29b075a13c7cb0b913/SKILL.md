---
name: "prepare-latest-git-worktree"
description: "Fetch current remote state and create a verified, task-specific Git worktree from the intended latest base, subject to current repository and filesystem authorization."
user-invocable: true
x-xiaoba-capability-handle: "cap_f8fb9cb029df4a29b075a13c7cb0b913"
x-xiaoba-transition-id: "transition-32f37e13-b695-4fa6-b67d-464a54ac9e75"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1058.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1058.jsonl#episode-episode:1:a79bf006:settlement-2026-07-28T06:20:47.743Z"
---

# Prepare a Latest Git Worktree

Use this skill when the user asks to update an existing Git repository from its remote and create a fresh worktree for a specific development task.

## Preconditions

- Confirm the repository and intended base branch with the user or from the current repository configuration.
- Require current authorization to access the repository and its remote, plus permission to create the worktree and branch in the chosen filesystem location.
- Do not assume that credentials, login state, paths, branch names, remote names, or commits from an earlier task remain valid.
- If authorization is absent, remote access fails, or the requested repository cannot be identified safely, stop and ask the user to resolve the prerequisite.

## Procedure

1. Inspect the existing checkout and its configured remotes before making changes.
2. Check for repository operations already in progress and avoid disturbing unrelated local changes.
3. Fetch the remote so the selected base can be resolved from current remote state.
4. Determine the requested base branch and verify that its remote-tracking reference exists after the fetch.
5. Derive a task-specific branch name and worktree location from the current request. Do not reuse an episode-specific path, branch, or commit.
6. Check that the proposed branch and destination do not already conflict with repository or filesystem state. Ask the user before choosing a materially different destination or overwriting anything.
7. Create the new branch and linked worktree from the verified remote-tracking base.
8. Verify the resulting worktree rather than relying only on command completion:
   - the worktree is registered with the repository;
   - the checked-out branch is the intended new branch;
   - the branch starts from the resolved remote base;
   - the worktree status is clean immediately after creation.

## Completion report

Report the repository, worktree path, new branch, remote base, resolved base commit, and verification result. Clearly distinguish verified state from any assumption. If any check could not be completed, report that limitation instead of claiming the worktree is ready.

## Boundaries

- This skill prepares a worktree; it does not implement the requested code change.
- Do not push branches, open pull requests, change remote configuration, delete worktrees, overwrite existing paths, or modify unrelated work without a separate explicit request and current authorization.
- Do not apply this pattern while the user is correcting or revising the setup request; first resolve the correction and reconfirm the desired repository, base, branch, and destination.
