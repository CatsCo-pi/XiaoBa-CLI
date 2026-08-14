---
name: "verify-github-push-write-access"
description: "Verify that the authenticated GitHub account can push to a target repository before claiming pull-request delivery, and treat a GitHub HTTP 403 push rejection as a missing write-permission blocker that is reported to the requester instead of being reported as a completed delivery."
user-invocable: true
x-xiaoba-capability-handle: "cap_d4bcf17d7d224c05a1ffe6c69ee0faad"
x-xiaoba-transition-id: "transition-a42118a1-a269-40a9-94f0-776aa44a2f2b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-10/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-10/catscompany_session_v2_catscompany_p2p_p2p_559_602_agent_usr559.jsonl#episode-episode:1:c87b1adc:settlement-2026-08-10T04:08:23.322Z"
---

# Verify GitHub Push Write Access

## Purpose
Verify that the authenticated GitHub account can push to the target repository before reporting that a pull request or code change was delivered, and treat a GitHub HTTP 403 push rejection as a missing write-permission blocker instead of a completed delivery.

## When to Use
- A task deliverable requires pushing local commits to a GitHub repository and/or opening a pull request (for example, a deliverable of "one focused GitHub pull request targeting <repo> main").
- You are about to claim that a GitHub PR, proposal, or change was delivered.

## Steps
1. Confirm the GitHub CLI session is valid before any push attempt (use the `verify-github-cli-session` capability).
2. Confirm the authenticated account has write access to the target repository. Do not assume write access from the task instructions, work bundle, or a valid login alone.
3. Finish the local change and run the repository's relevant test suite first (in the observed episode, `go test ./server/...` passed before the push attempt).
4. When the push is rejected with GitHub HTTP 403:
   - Interpret it as an authorization blocker: the authenticated GitHub account lacks write access to that repository.
   - Do not claim that the PR or proposal was created, and do not fabricate delivery confirmations or PR links.
   - Report the local completion state that is actually available: the local commit (its hash) and the test results that passed.
   - State the blocker explicitly — target repository, 403 status, missing write permission — so the requester can arrange proper access or run the push with an authorized account.

## Boundaries
- This skill does not grant, inherit, or assume repository write access. It requires an available authenticated GitHub CLI session and explicit current authorization for the target repository.
- It does not cover obtaining credentials, verification codes, or escalating permissions, and nothing here is evidence that any account holds write access.
- Episode-specific details are not reusable defaults: the repository (buildsense-ai/cats-company), account (CatsCo-pi), local commit (723f8ca), working branch, and the unmerged notification-title change.
- The underlying code change (notification titles including the session name) was implemented and locally tested but never delivered, reviewed, or merged; this skill covers delivery authorization handling only, not how to implement that change.
