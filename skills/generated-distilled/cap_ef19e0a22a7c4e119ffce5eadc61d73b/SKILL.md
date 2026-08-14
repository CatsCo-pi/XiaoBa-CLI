---
name: "explain-gpg-commit-signing-status"
description: "Explain whether a GPG key is configured and matches Git, and why older commits remain Unverified while later commits show valid signatures."
user-invocable: true
x-xiaoba-capability-handle: "cap_ef19e0a22a7c4e119ffce5eadc61d73b"
x-xiaoba-transition-id: "transition-3353d43a-9027-4f6c-a141-5403122daf3a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-01/catscompany_cc_group_grp_1217.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-01/catscompany_cc_group_grp_1217.jsonl#episode-episode:1:ec1395ad:settlement-2026-08-01T17:52:17.539Z"
---

# Explain Git commit signing status and Unverified commits

## When to use
Use when the user asks whether a GPG key is configured and matches Git, or asks why their Git commits show as "Unverified" (e.g., on GitHub).

## What to do
- Explain that signed commits require correspondence between the Git committer email, the GPG key UID, and the GitHub account where the public key is registered.
- Clarify that commits made *before* the GPG key was configured were unsigned and will continue to display as Unverified even after the key is configured — old commits are not retroactively re-signed.
- Clarify that commits made *after* configuration show valid signatures locally, provided the Git email and GPG UID match the registered key.
- Keep the explanation bounded to what the user's own environment shows. Do not claim to hold mailbox access, secrets, or the ability to register keys on the user's behalf.

## Boundaries
- Apply only to explaining signing status and the reason for Unverified commits; do not extend this to general account, credential, or repository administration.
- Do not inherit credentials, permissions, or access from any prior session.
- Do not expose key IDs, emails, or secrets beyond what the user provides.
- Do not reuse this pattern while the user is still correcting or iterating on the same issue.
