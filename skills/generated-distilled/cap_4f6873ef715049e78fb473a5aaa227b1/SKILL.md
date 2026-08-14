---
name: "pull-repo-into-runtime-without-rebuild"
description: "Pull a user-named GitHub repository's main branch into the runtime working tree while preserving local changes and resolving conflicts, without rebuilding or restarting the service."
user-invocable: true
x-xiaoba-capability-handle: "cap_4f6873ef715049e78fb473a5aaa227b1"
x-xiaoba-transition-id: "transition-7f806fbe-7c97-481b-8379-3319a49a14fd"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1263.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1263.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1263.jsonl#episode-episode:1:00db4b56:settlement-2026-08-04T05:16:28.074Z"
---

# Pull a Named GitHub Repo into the Runtime Without Rebuild

## When to use
Use this capability when the user explicitly asks, in the current request, to pull a named GitHub repository into the runtime's working tree and indicates that no rebuild should happen yet. Recognizable trigger: an instruction that names a GitHub repo (URL or name) and asks to "pull into runtime, don't rebuild" (e.g., "现在pull一下 https://github.com/pi-dal/XiaoBa-CLI 到你的runtime，先不要rebuild").

Require an explicit current instruction naming the repository. Do not apply this pattern from memory of prior sessions, and do not extend it to repositories the user has not named in the current request.

## Guidance
- Identify the target repository from the user's instruction and confirm the runtime already has a checkout of it; this operation updates that existing checkout from the remote's main branch.
- Merge `origin/main` (the remote's main branch) into the runtime's local working tree.
- Preserve existing local changes; if conflicts arise, resolve them rather than discarding local work.
- Do not rebuild and do not restart the service unless the user explicitly asks. A request to "not rebuild yet" means only the pull/merge step is in scope.
- Report completion briefly: state what was merged and confirm that no rebuild and no service restart were performed.

## Boundaries
- This covers only the pull/merge step. Rebuild and service restart are out of scope unless separately requested by the user.
- The runtime must already have the needed access: write access to the local checkout and network access to GitHub. This capability does not grant or assume credentials, repository access, or permissions beyond what is already present; it also does not include pushing to any remote.
- The observed completion was the assistant's self-report from a single turn. Confirm the actual working-tree state before claiming success rather than relying on the prior report.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- Scope stays narrow: the pattern is evidenced for one named repository pull with local changes preserved; it is not a general repository-maintenance or deployment workflow.
