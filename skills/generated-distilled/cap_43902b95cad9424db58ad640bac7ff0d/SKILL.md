---
name: "create-cats-company-media-preview-worktree"
description: "Create and verify a fresh local Git worktree in the cats-company repository, based on the latest origin/main, to work on fixing image and video preview issues."
user-invocable: true
x-xiaoba-capability-handle: "cap_43902b95cad9424db58ad640bac7ff0d"
x-xiaoba-transition-id: "transition-50cbca15-3804-45c1-a1d7-6d80e1523eb8"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1163.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1163.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1163.jsonl#episode-episode:1:cd91bd73:settlement-2026-07-30T17:09:36.740Z"
---

# Create cats-company media-preview worktree

## Purpose
Create and verify a fresh local Git worktree in the cats-company repository, based on the latest `origin/main`, to work on fixing image and video preview issues.

## When to use
Use when the user explicitly asks to create a new, latest worktree in the cats-company repository to fix image and video preview problems (for example: "新建一个cats-company最新的worktree，目的是修复图片和视频预览问题").

Do NOT use:
- While the user is correcting or iterating on the task.
- For other repositories or for purposes the user has not stated.
- For PWA worktree creation — that is handled by the separate skill `create-cats-company-pwa-worktree`; keep the two capabilities distinct.
- To perform the media-preview fix itself; this capability only covers creating and verifying the worktree.

## Steps
1. Confirm the user's current, explicit request and the stated fix purpose (image/video preview). Do not proceed without an explicit request for this repository and this purpose.
2. Fetch the latest `origin/main` to determine the current base. Do not reuse the episode's commit `bf511bd` — that was the latest base at episode time; re-derive the current latest base at execution time.
3. Create the worktree at a purpose-named path (e.g., `/root/worktrees/cats-company-media-preview`) on a fix-purpose branch (e.g., `fix/media-preview`) based on the latest `origin/main`.
4. Verify with actual command output (e.g., `git worktree list`, `git status`) that the worktree exists, the branch is correct, the base is the latest `origin/main`, and the workspace is clean before reporting completion.

## Boundaries
- The path, branch, and base commit reported in the source episode are example outcomes, not reusable constants; derive them from the current repository state.
- The episode did not capture independent command output corroborating the reported path, branch, base, or clean-workspace status; confirm each item with real output before claiming success.
- This guidance grants no authorization beyond the observed episode. Require the user's current explicit request; do not extend to other repositories, branches beyond the stated fix purpose, or other state-changing operations.
