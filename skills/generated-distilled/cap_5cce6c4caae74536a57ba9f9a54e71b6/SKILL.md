---
name: "stop-recovery-preserve-worktree"
description: "Halt an in-progress recovery/repair operation immediately upon an explicit user STOP instruction, preserve the worktree and evidence exactly as-is, and reply only with acknowledgement plus a current git status summary (branch, HEAD, modified/untracked file counts) without committing, pushing, opening a PR, or submitting a Candidate."
user-invocable: true
x-xiaoba-capability-handle: "cap_5cce6c4caae74536a57ba9f9a54e71b6"
x-xiaoba-transition-id: "transition-eae3b7fc-d369-47d1-bfed-a8ad77fc9450"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#episode-episode:2:a6fa11db:settlement-2026-08-07T07:36:38.541Z"
---

# Stop In-Progress Recovery and Preserve Worktree

## Trigger
Apply when a user explicitly commands **STOP** for an in-progress recovery, repair, or restoration operation (for example, a historical provider foundation recovery) and states binding constraints such as:
- do not modify the runtime/source code,
- do not repair or revert the historical worktree,
- do not commit, push, open a PR, or submit a Candidate,
- preserve the existing worktree and all evidence exactly as-is, and
- reply only with acknowledgement and the current git status summary.

## Action
1. Halt the in-progress recovery/repair operation immediately; perform no further modifications, reverts, or file deletions.
2. Leave the existing worktree and all evidence exactly as-is.
3. Do not commit, push, open a PR, or submit a Candidate.
4. Reply only with an acknowledgement plus a current git status summary.

## Reply format
Acknowledge the stop in the language of the user's message, then report the git status facts actually observed at that moment (never hard-code values from a prior episode):
- current branch name,
- current HEAD,
- counts of modified and untracked files,
- an explicit statement that nothing was committed, pushed, opened as a PR, or submitted as a Candidate.

## Boundaries
- Only apply when the new task matches this user-facing capability: an explicit STOP instruction with the prohibitions above, aimed at an in-progress recovery/repair operation.
- Do not reuse the pattern while the user is correcting or iterating on the same task.
- Do not inherit any commit, push, PR, or Candidate-submission privileges from this episode; this skill only covers halting and reporting, never authorizing git or submission operations.
- Do not generalize to arbitrary recovery tasks, account operations, credentials, or other externally stateful work beyond this evidence.
