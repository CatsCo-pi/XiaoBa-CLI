---
name: "create-cats-company-pwa-worktree"
description: "Create and verify an additional local Git worktree for PWA work in the cats-company repository, using current path, branch, base, and authorization details."
user-invocable: true
x-xiaoba-capability-handle: "cap_7eb2777cc3b0407e859ca6b1491cc9be"
x-xiaoba-transition-id: "transition-c6a2ae84-1a0b-40ca-8d11-9c2685209cb1"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#episode-episode:1:7a477c98:settlement-2026-07-28T03:52:39.237Z"
---

# Create a cats-company PWA worktree

Use this skill when the user asks to create an additional local Git worktree for PWA work in the `cats-company` repository.

## Preconditions

- Obtain current authorization to modify the local repository and filesystem.
- Confirm the repository location is available in the current environment.
- Resolve the destination path, branch name, and base revision from the current request or current repository state. Do not reuse `/root/worktrees/cats-company-pwa`, `feat/pwa`, or `origin/main` as defaults merely because they appeared in the observed episode.
- If the requested path or branch already exists, stop and report the conflict instead of overwriting or deleting anything.
- Access or update a remote only when currently authorized and needed for the requested base revision.

## Procedure

1. Inspect the current `cats-company` repository and its existing worktrees.
2. Resolve the requested base revision before creating the branch and worktree. If the user asks for the latest remote base, update and verify that remote reference first.
3. Create the new branch and attach it to the additional worktree at the resolved destination.
4. Verify the result from Git: the worktree is registered, its path and checked-out branch match the request, and its working tree status is known.
5. Report the verified path, branch, base revision, and working-tree status. Do not claim the worktree is clean or based on the latest remote revision unless the current verification establishes those facts.

## Boundaries

- Apply only to creating an additional `cats-company` worktree for PWA work.
- Do not infer filesystem permission, repository authorization, remote credentials, or an available login state from the prior episode.
- Do not delete, reset, overwrite, or repurpose an existing branch or worktree without a separate explicit request and current authorization.
- When the user is correcting or revising the task, follow the correction rather than reapplying the earlier path, branch, or base values.
