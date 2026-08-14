---
name: "merge-to-latest-remote-main"
description: "Merge the current branch forward to the latest remote main (origin/main) without conflicts, preserving local untracked files, verifying the build, and reporting runtime test outcomes accurately, without pushing to the remote unless explicitly requested."
user-invocable: true
x-xiaoba-capability-handle: "cap_092d9c791aee406a92efb44d0f3b6766"
x-xiaoba-transition-id: "transition-e2827cd0-3087-4281-9017-aeb92ce5bb40"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#episode-episode:2:e0a1bf7c:settlement-2026-07-30T15:59:07.571Z"
---

# Merge Current Branch to Latest Remote Main

## Trigger
Apply when the user asks, or confirms a prior proposal, to merge/advance the current branch forward to the latest remote main (for example, "帮我合并推进到最新的远程main"). The observed episode was such a confirmation followed by a completed merge.

## Behavior
1. Update the local view of the remote first: fetch/refresh `origin/main` so the current branch can be advanced against the latest remote state.
2. Merge the current branch with `origin/main` (fast-forward or regular merge) so the current branch contains the latest `origin/main`, without conflicts.
3. Preserve local untracked files — do not clean, stash-remove, or delete them as part of the merge.
4. Verify the build passes after the merge.
5. Report runtime test outcomes accurately, including failures and cancellations as observed (for example, "1243 passed, 8 failed, 4 cancelled").
6. Do not push to the remote unless the user explicitly requests it. The observed episode stopped at a successful local merge without pushing.

## Boundaries
- Only applies when the user explicitly requests merging/advancing to the latest remote main. Do not reuse the pattern while the user is correcting or iterating on the task.
- Derived from a single completed turn; do not overgeneralize to conflict negotiation, rebasing, force-push, push/deploy, or test-fixing workflows.
- Do not claim full test health when failures or cancellations exist; report them exactly as observed.
- Do not push to the remote, alter remote state, or perform other externally stateful actions without explicit current user request and authorization. This skill inherits no repository access, credentials, or permissions from the episode.

## Verification
- Confirm the merge completed with no conflicts and the current branch now contains the latest `origin/main`.
- Confirm local untracked files remain unchanged and the build passes.
- Report the exact runtime test counts, and state explicitly that the remote push was not performed unless the user requested and confirmed a push.
