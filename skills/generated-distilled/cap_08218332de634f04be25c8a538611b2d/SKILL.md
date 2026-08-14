---
name: "confirm-local-sync-no-remote-push"
description: "Confirm, when asked, that git work was kept local (fetch + local merge, no push) and that remote main is unchanged, with any new merge commit existing only on the local branch."
user-invocable: true
x-xiaoba-capability-handle: "cap_08218332de634f04be25c8a538611b2d"
x-xiaoba-transition-id: "transition-cc1b3ec4-3c74-4846-90f9-812f65b5b083"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#episode-episode:3:3fcc4dcc:settlement-2026-07-30T16:00:34.563Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1161.jsonl#turn-3:user-intent"
---

# Confirm Local Git Sync Without Remote Push

## When to use
Use when the user asks to confirm that git work was kept local — for example, "let me track the remote locally" or "you didn't push anything to remote main, right?" — and wants assurance that the remote repository was not modified.

## What to do
- Answer the confirmation directly and honestly, based only on the operations that were actually performed in this session.
- If only `fetch` and a local `merge` were performed and no `push` was executed, state that clearly: remote `main` is unchanged, and any new merge commit exists only on the local branch.
- Do not claim anything was pushed to the remote unless a push was actually executed.
- Reply in the user's language (the observed exchange was in Chinese).

## Boundaries
- Applies to a confirmation conversation about local-vs-remote git state, not to executing new git operations or pushing changes.
- Only assert what the actual operation history supports; do not assume repository access or permissions beyond what was exercised.
- Do not hard-code episode-specific branch names or commit counts as reusable defaults; refer to the actual local branch in the current context.
- This skill is derived from a single completed exchange; keep responses narrow and do not extend it to broader repository or workflow guidance.
