---
name: "check-github-cli-auth-before-following"
description: "Check GitHub CLI availability and authenticated identity on lgy02 before a requested GitHub follow operation, stopping for interactive user authorization or unresolved targets."
user-invocable: true
x-xiaoba-capability-handle: "cap_0aa5ace6cae24a6ab9be1e93223f769b"
x-xiaoba-transition-id: "transition-2b5c9867-59a9-42ef-9706-aee458f82dc7"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1046.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1046.jsonl#episode-episode:2:1f9daff7:settlement-2026-07-27T11:41:32.706Z"
---

# Check GitHub CLI Authorization Before Following

Use this skill when the user asks to prepare GitHub CLI on `lgy02` as a prerequisite to following GitHub accounts.

## Procedure

1. Check whether `gh` is installed and report the detected version. Do not assume the version observed in prior work is still current.
2. Check the current GitHub CLI authentication state without requesting or exposing credentials.
3. If authentication is absent or identity validation fails, stop before performing any follow action. Ask the user to run `gh auth login` interactively on `lgy02` and complete GitHub authorization themselves.
4. After the user reports that authorization is complete, re-check the authenticated GitHub identity before considering any account operation.
5. Require an explicit list of GitHub accounts to be followed. Do not infer the unresolved contributors or reuse an episode-specific count.
6. Report the readiness result clearly: CLI availability, whether an authenticated identity was verified, and whether the target account list is complete.

## Boundaries

- This skill covers the authorization and readiness check only. The evidence does not establish that any GitHub account was successfully followed.
- Do not inherit a prior login, authorization, identity, target list, or permission.
- Do not accept or handle plaintext passwords, access tokens, verification codes, or other secrets on the user's behalf.
- Defer any externally stateful GitHub action until current authorization, verified identity, explicit targets, and permission for that action are available.
