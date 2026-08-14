---
name: "update-local-xiaoba-repo"
description: "Update the user's local Xiaoba project repository from its remote over HTTPS, report current branch divergence and untracked files, and request explicit confirmation before merging origin/main into the current branch."
user-invocable: true
x-xiaoba-capability-handle: "cap_56959e0deac048ff8bc27ce916bf9297"
x-xiaoba-transition-id: "transition-ad56306e-8752-49c1-9980-7de57a2829dd"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#episode-episode:1:d782cb04:settlement-2026-07-30T15:45:54.521Z"
---

# Update Local Xiaoba Project Repository

## Purpose
Help the user update their local Xiaoba project repository (user phrasing: "我想让你帮我更新一下我本地小八的项目仓" / "help me update my local Xiaoba project repository"). This capability is derived from a single completed interaction and is intentionally narrow.

## When to use
- Use when the user asks to update the local Xiaoba project repository against its remote.
- Do not reuse while the user is correcting or iterating on the current task.
- Do not extend to other repositories, general Git workflows, or a broader repository-management capability; the evidence does not support that.

## Prerequisites
- Confirm current authorization for the repository and an available login/credential state for the HTTPS remote before any remote operation. Do not inherit credentials or permissions from prior sessions.
- Do not assume authority to modify branch history, the index, or working-tree files; obtain explicit confirmation before the merge step.

## Steps
1. Update the repository from its remote over HTTPS so the remote state is current.
2. Inspect the actual local repository state with Git (do not rely on previously reported numbers):
   - Compare the current feature branch with its same-named remote branch.
   - Determine how the current branch relates to main (e.g., commits behind).
   - Check for untracked files in the working tree.
3. Report the state concisely: remote updated, local-branch vs remote status, divergence from main, and presence of untracked files.
4. If the current branch is behind main and/or untracked files exist, ask the user for explicit confirmation before merging origin/main into the current branch. Do not perform the merge without that confirmation.

## Boundaries
- Covers: updating from the remote over HTTPS, assessing and reporting branch/working-tree state, and requesting confirmation before merging origin/main.
- Does not cover: performing the merge, resolving conflicts, or pushing changes to the remote (no evidence any such step was completed).
- The specific state numbers from the source episode (e.g., "45 commits behind") are not reusable; verify repository state at execution time.
- Scope is limited to the Xiaoba project repository.

## Risks
- Merging origin/main into a branch that is behind main with untracked files can cause conflicts or unintended working-tree changes; inspect and confirm first.
- HTTPS remote operations imply network and repository access; confirm authorization and login state each time.
