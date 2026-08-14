---
name: "verify-historical-attempt-recovery"
description: "Verify whether a historical Attempt can be recovered as a Candidate by checking local repository state and remote push/PR evidence; emit a Candidate event only on an exact match of branch, worktree contract, Attempt id, and hashes, otherwise send one concise blocker report without fabricating anything or modifying repository files."
user-invocable: true
x-xiaoba-capability-handle: "cap_06a351c42e9241aeaba7a2aaaaa476e4"
x-xiaoba-transition-id: "transition-ce68237a-28f7-4bd9-b92e-f4007c690bdc"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#episode-episode:1:2d235e52:settlement-2026-08-07T07:16:04.767Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#turn-1:user-intent"
---

# Verify Historical Attempt Recovery (Candidate)

## When to use
Use when a direct instruction asks to recover a **Candidate** for a specific historical Attempt (identified by its Attempt id / Work item id), typically because the controller received `runtime_started` but **no** `candidate_submitted` for that Attempt. This skill covers verification-first recovery: confirm whether the historical Attempt produced a real push/PR, and only emit a Candidate event when the evidence matches exactly; otherwise send a concise blocker report.

## Required inputs
- The exact Attempt id and Work item id from the instruction (never reuse ids from this episode).
- The Topic/recipient to which the Candidate event or blocker report must be sent.
- The original `execute_attempt` packet for the Attempt, to verify worktree/branch, contract hashes, lease, and push/PR status.
- Current access to the repository and remote — require explicit current authorization and an available login state. Do not inherit any credentials, OAuth access, or private-repository permissions from this episode.

## Verification steps
1. Read the original `execute_attempt` packet and record the exact worktree/branch, contract hashes, lease, and whether that historical Attempt produced a push and/or PR.
2. Inspect local repository state: current HEAD, branch, and whether there are only uncommitted changes.
3. Inspect the remote: whether the contract branch exists and whether a PR with a matching head SHA exists. Do not rely on PR numbers alone — branch, worktree contract, Attempt id, and hashes must all match.
4. Only when a real matching PR and head SHA exist, build the Candidate event using only verified historical Attempt evidence and send the resulting JSON verbatim to the Topic.

## Decision rule
- **Matching evidence exists** (user-instructed branch; not executed in the observed episode): emit the Candidate event with only verified historical Attempt evidence.
- **Matching evidence is missing**: send one concise blocker report stating the exact missing evidence (e.g., missing push/PR evidence). Do not fabricate a Candidate and do not change repository files.

Only the blocker-report branch was actually performed in the observed episode: the assistant reported that HEAD remained at baseline `8cad010` with only uncommitted changes and no contract branch, matching PR, or head SHA on the remote, so no Candidate was generated. The emit-Candidate branch is the user-instructed conditional rule and was not executed in this episode.

## Boundaries
- Applies only to recovery/verification of a specific historical Attempt; do not generalize to arbitrary PR review, branch operations, or cross-repository changes.
- Never fabricate a Candidate when push/PR evidence is missing; a blocker report is the correct outcome.
- Never modify repository files as part of the recovery.
- Do not poll to discover work; act only on a direct native instruction.
- Do not hard-code commit hashes, Attempt ids, PR numbers, or branch names from the episode; resolve them for the current task.
- Do not inherit access or permissions from this episode; require current authorization and login state at execution time.

## Evidence basis
Derived from one completed episode: a direct recovery instruction for historical foundation Attempt `attempt-wi-xiaoba-provider-foundation-20260806082019-f68b886d` (Topic p2p_559_602), in which the source instruction and assistant used the native term **Candidate**.

The episode outcome is known only through the assistant's reported response: the assistant reported that HEAD remained at baseline `8cad010` with only uncommitted changes; the remote had no contract branch and no matching PR or head SHA; therefore no Candidate was generated. The bundle contains no original `execute_attempt` packet, no PR details, and no independent remote state beyond the assistant's claim; whether a matching PR ever existed is unresolved. The episode settlement record shows status `eligible` at 2026-08-07T07:16:04.767Z; no independent user feedback or contradiction check is present in the bundle. Only the blocker-report branch was performed; the emit-Candidate branch is the instructed conditional and was not executed.
