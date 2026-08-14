---
name: "request-github-device-authorization"
description: "When GitHub device-flow authorization is pending and blocks delivery (e.g., opening a PR), pause the dependent work, present https://github.com/login/device with the current one-time code to the user, and wait for explicit confirmation before continuing."
user-invocable: true
x-xiaoba-capability-handle: "cap_eb61013b21c54a8baa44aca8123cdd5c"
x-xiaoba-transition-id: "transition-adadad27-2940-49fc-9e85-61091ff8aa33"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-12/catscompany_cc_group_grp_1560.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-12/catscompany_cc_group_grp_1560.jsonl#episode-episode:3:82b4ca87:settlement-2026-08-12T15:57:32.924Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-12/catscompany_cc_group_grp_1560.jsonl#turn-3:user-intent"
---

# Request GitHub Device-Flow Authorization

## Purpose
When a delivery is blocked by a pending GitHub device-flow login, pause the dependent work, surface the authorization step to the user, and wait for explicit confirmation before continuing. Do not proceed with, or claim completion of, delivery while authorization is still pending.

## When to use
- A task (for example, delivering an open pull request) depends on a GitHub login, and the device-flow authorization has not yet completed.
- A one-time device code has been issued for the active login session, but the user has not yet authorized it at the device authorization page.

## How to proceed
1. Do not continue delivery steps that depend on the GitHub login while the device-flow authorization is pending.
2. Tell the user to open the official device authorization URL (`https://github.com/login/device`) and enter the one-time device code from the current active login session.
3. Pause and wait for the user to confirm that they completed the authorization.
4. Only after explicit user confirmation, verify that the login is actually authorized before performing the blocked delivery action (e.g., opening the PR). Do not assume the authorization succeeded.

## Boundaries
- Use only the device code issued for the current session; never reuse or hard-code a device code from a prior session.
- Never handle, store, or transmit verification codes, tokens, passwords, or other secrets; the user performs the authorization in their own browser.
- Do not inherit the source episode's login identity or access (e.g., the "Nobody-ly" Developer login). Require explicit current authorization and a verified login state before any account- or repository-touching action.
- The source episode shows only the authorization request; it does not show the PR being created or the authorization completing. Treat delivery as unfinished until the user confirms authorization and the actual delivery (e.g., an open PR) is verified.
- This guidance covers only the request-and-pause step, not PR creation, cloning, pushing, or other delivery mechanics.
