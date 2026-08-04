---
name: "clone-repository-locally"
description: "Place an explicitly requested repository clone or worktree in a user-approved local workspace while preserving prior copies unless removal is separately requested."
user-invocable: true
x-xiaoba-capability-handle: "cap_6140fd57f31f454895aa33180aa5a22d"
x-xiaoba-transition-id: "transition-d9ad8442-d40a-4c1f-b391-faa1f924b635"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-7:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:7:b8efc900:settlement-2026-07-27T10:53:27.323Z"
---

# Clone Repository Locally

Use this capability when a user explicitly asks for a repository clone or worktree to be placed in the local workspace rather than at a prior or remote location.

1. Confirm the intended local destination and that current authorization and filesystem access are available for that destination. Do not assume access to any previously used path.
2. Perform the clone or worktree setup only in the user-approved local location.
3. Do not delete or alter an existing copy at another location, including a remote copy, unless the user explicitly requests that action.
4. Verify the resulting repository and worktree state with current command output before reporting paths, branch names, or cleanliness.
5. State separately whether an earlier copy was retained, moved, or removed; do not imply deletion when none was requested.

This guidance is limited to explicit requests about repository placement. It does not authorize filesystem changes, remote operations, or removal of prior copies, and it should not be applied while the user is still correcting or iterating on the placement request.
