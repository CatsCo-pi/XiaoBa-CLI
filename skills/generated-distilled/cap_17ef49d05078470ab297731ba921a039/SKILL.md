---
name: "pull-upstream-updates"
description: "Pull the latest origin/main updates into the local repository after the user indicates they have pushed new changes — including repeated pull requests — preserving local changes and leaving no conflict remnants, verified from actual Git state."
user-invocable: true
x-xiaoba-capability-handle: "cap_17ef49d05078470ab297731ba921a039"
x-xiaoba-transition-id: "transition-64865fcf-bd6f-432f-9535-e5d677c13bbe"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1318.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1318.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1318.jsonl#episode-episode:1:4f593800:settlement-2026-08-06T10:09:47.485Z"
---

# Pull Upstream Updates

## When to use
Use when the user indicates they have pushed or updated changes on the remote (e.g., `origin/main`) and asks to pull again / bring the local repository in sync with those updates. This includes repeated "pull again" requests after further remote updates (e.g., "再次 pull，我又更新了" — "pull again, I've updated"). Do not use for other Git operations not shown in the evidence (push, rebase, force-push, branch creation, etc.).

## Prerequisites
- An existing local Git repository with a configured `origin` remote and a checked-out branch tracking `origin/main`.
- This episode does not establish any credentials, repository access, or permissions. Only operate where the current session already has valid access; do not inherit push authority or access beyond what is currently present.

## Steps
1. Confirm intent: the user updated the remote and wants the local branch brought in sync (a pull/merge of upstream changes, not a one-off file fetch).
2. Run `git pull` for `origin/main` into the local branch (fetch + integrate).
3. Verify the outcome from the actual Git state at execution time — do not assume it from the prior episode:
   - `git status` — confirm the merge completed cleanly with no conflict remnants (no unresolved markers, no merge conflicts reported).
   - `git log -1` (or equivalent) — confirm the resulting merge commit hash.
   - `git status` / `git diff` / stash state — confirm local changes (uncommitted or locally committed work) are fully preserved.
4. Report to the user only what the command output confirms: the merge commit hash, that no conflict remnants remain, and that local changes were preserved.

## Verification / completion
- The merge result commit hash is reported from actual Git output, not from prior-episode text.
- No conflict remnants are confirmed via `git status` at execution time.
- Local changes are confirmed preserved via `git status` / `git diff` at execution time.
- Do not claim build or test status; the observed episode did not run build or tests ("未 build、未测试"), so the build/test state is unverified.

## Boundaries
- Based on a single pull-and-merge round; it does not cover conflict-resolution strategies for merges that actually conflict.
- The observed episode did **not** run build or tests; do not add build/test steps or claim build/test verification beyond the evidence.
- Do not reuse this pattern while the user is actively correcting or reworking the pull's outcome or deliverable; repeated "pull again" requests are in scope by design.
- Do not extend this capability to other VCS operations (push, rebase, force-push, branch creation, etc.) not shown in the evidence.
