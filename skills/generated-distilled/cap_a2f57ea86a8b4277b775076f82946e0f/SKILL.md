---
name: "verify-cross-device-push-visibility"
description: "Verify that push messages sent on one device remain visible on other online devices (cross-device WebSocket visibility), make fixes in a new worktree, and merge to main only with corroborated test evidence and current authorization."
user-invocable: true
x-xiaoba-capability-handle: "cap_a2f57ea86a8b4277b775076f82946e0f"
x-xiaoba-transition-id: "transition-541e0242-50af-42e5-8e07-6c2353276097"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1050.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1050.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1050.jsonl#episode-episode:1:412a78b4:settlement-2026-08-03T07:32:06.396Z"
---

# Verify Cross-Device Push Visibility

## When to Use
Use when the user asks to confirm that push/message delivery works on the latest main of a repository, especially for a cross-device visibility expectation: a message sent on one device (e.g., a phone) should also be visible on that same device even when another device (e.g., an online computer) is active. Also applies when a fix for such visibility is requested.

## Inputs Needed
- The repository and branch to check (e.g., `buildsense-ai/main`) and confirmation that you currently have authorization to read it — and, if a merge is requested, to push/merge to that branch. Do not inherit repository access, merge, or CI permissions from the prior episode.
- The specific cross-device scenario and expected behavior: which device sends, which device is online, and where the message must appear.

## Guidance
1. Check the latest state of the repository's main branch before judging whether push currently works.
2. Treat the cross-device expectation as the acceptance criterion: a message sent on device A must also appear on device A when device B is online, and appear wherever the user expects.
3. Make the fix in a new worktree; the user explicitly prefers this workflow for the change. If the worktree status is unclear in the working session, confirm the change was isolated in a new worktree before merging.
4. When verifying WebSocket behavior, cover the dimensions evidenced in this episode: the visibility handshake, change reporting, and recovery forced reconnect.
5. Report test results only with corroborating output. The episode claimed 27 targeted WebSocket tests passed without including test logs, so reproduce or obtain actual test output before asserting pass/fail.
6. Merge to upstream/main only after validation evidence exists and current push/merge authorization is confirmed; verify the working tree is clean yourself rather than repeating prior claims.

## Boundaries
- Do not reuse this pattern while the user is still correcting or iterating on the same issue.
- The evidence is one completed turn of cross-device push visibility verification; do not generalize to arbitrary WebSocket architecture, unrelated push subsystems, or other repositories.
- Do not inherit credentials, repository authorization, or merge/CI side effects from the episode; require current authorization and validation at execution time.
