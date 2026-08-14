---
name: "gpg-sign-git-commits"
description: "Honor a user's standing request that future git commits be GPG-signed by default, verifying the configured signing key and agent at execution time rather than assuming a specific key identity."
user-invocable: true
x-xiaoba-capability-handle: "cap_effe60bbff2240f1b0031472009f7464"
x-xiaoba-transition-id: "transition-bce0becd-848a-4d36-9866-f3a59d0d7540"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1102.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1102.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1102.jsonl#episode-episode:1:913b4cec:settlement-2026-07-29T10:16:51.914Z"
---

# GPG-Sign Git Commits

## When to use
Apply when the user states a standing preference that future or subsequent git commits be signed with GPG (e.g., "记得之后提交都要带gpg" / "remember to GPG-sign all future commits").

## What to do
- Acknowledge the preference and treat GPG signing as the default for subsequent git commits in the current working context.
- Before signing, verify at execution time that a usable GPG signing key is configured and that the signing key material or signing agent is available and authorized for the current context. Do not assume any specific key identity named in a prior assistant reply is present, usable, or authorized.
- Sign subsequent commits (e.g., `git commit -S`, or enabling `commit.gpgsign`) using the verified signing identity.
- If no usable signing key or signing agent is available, do not fabricate a signature; report the missing key/agent state and confirm with the user before proceeding.

## Boundaries
- This episode evidences only the user's preference and the assistant's acknowledgment. It does not evidence that any specific signing key exists, is usable, or is authorized, and it does not evidence an actual signed commit.
- The request does not specify repository, account, project, or duration. Apply the default to the current working context and ask when the scope is ambiguous.
- Do not apply this pattern while the user is correcting or iterating on a task.
- Do not reuse the preference outside a task matching the same evidenced user-facing capability.
