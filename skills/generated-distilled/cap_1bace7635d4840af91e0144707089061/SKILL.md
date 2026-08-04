---
name: "verify-github-cli-session"
description: "Verify whether a GitHub CLI or OpenCLI session is usable by confirming a provisional status result with an identity check."
user-invocable: true
x-xiaoba-capability-handle: "cap_1bace7635d4840af91e0144707089061"
x-xiaoba-transition-id: "transition-df47ee65-3007-4543-ace4-73df54b2681d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1027.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1027.jsonl#episode-episode:1:e9f1b298:settlement-2026-07-27T08:02:20.768Z"
---

# Verify GitHub CLI Session

Use this when a GitHub CLI or OpenCLI status check needs confirmation and the task is limited to determining whether a usable session exists.

1. Treat a positive status probe as provisional.
2. Confirm the session with an identity command such as `whoami`.
3. If identity verification reports no valid session, report that the login is incomplete even if the status probe claimed the user was signed in.
4. State that an interactive authorization page must be completed before repeating verification when that page is already open.

Do not claim that authentication succeeded until identity verification confirms a valid session. Do not enter credentials, handle verification codes, or initiate or complete account authorization; require explicit current authorization and an available login state for any such work.
