---
name: "pull-latest-without-build"
description: "Pull the latest code from a specified remote branch into the current branch and resolve conflicts, without building, restarting, or pushing."
user-invocable: true
x-xiaoba-capability-handle: "cap_9751bd84ed1b4b469a0c2ac6ece3a201"
x-xiaoba-transition-id: "transition-ebbdb92d-6fcf-4daf-a99f-85b384d067d6"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1132.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1132.jsonl#episode-episode:1:afbc53e5:settlement-2026-07-30T06:51:55.573Z"
---

# Pull Latest Code Without Build or Restart

## When to use
Use when a user asks to pull the latest code from a named remote branch (e.g., `pi-dal/main`) into the current branch and resolve any conflicts, while explicitly saying not to build or restart — for example "现在pull一下...最新代码，先不要build重启啥的，只需要pull并解决冲突".

Do not reuse this pattern while the user is correcting or iterating on the task, or when the request implies a broader build/deploy/CI workflow.

## Steps
1. Identify the target remote branch. The user may name it as `<owner>/<branch>` (e.g., `pi-dal/main`). Before merging, confirm which configured remote alias corresponds to that name (for example, whether `origin` maps to `pi-dal`). Do not assume the requested remote name and the configured remote alias are identical.
2. Pull the latest code from that remote branch into the current branch and resolve any conflicts that arise.
3. Verify the outcome against the actual repository state (e.g., `git status` / merge output): the tracked worktree should be clean after the merge, and note the resulting merge commit. The observed completion is a single-turn report; confirm the real merge result rather than restating it.
4. Stop after the pull/merge. Do not build, do not restart services, do not push, and leave existing untracked files untouched.

## Boundaries
- Applies only to the pull-and-resolve-conflicts operation with an explicit no-build / no-restart constraint; it does not cover build, deploy, restart, or push steps.
- Requires a currently available local repository and current authorization; do not inherit remote access or credentials from the observed episode.
- Do not extend this pattern to arbitrary repository or deploy workflows beyond this bounded pull-and-merge operation.
