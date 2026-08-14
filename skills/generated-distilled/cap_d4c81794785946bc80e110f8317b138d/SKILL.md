---
name: "cloud-control-openapi-primary"
description: "Control cloud instances primarily via the official OpenAPI, with OpenCLI login console as auxiliary and cloud assistant/SSH inside instances; paid or destructive operations require permission and price verification plus explicit user confirmation."
user-invocable: true
x-xiaoba-capability-handle: "cap_d4c81794785946bc80e110f8317b138d"
x-xiaoba-transition-id: "transition-a3302ed6-cbe7-4c27-bb0a-c55558d4b884"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-12:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:12:c95b9449:settlement-2026-07-29T18:31:56.820Z"
---

# Cloud Control via OpenAPI (OpenCLI Auxiliary)

## When to use
Use when the user asks about, or expects, control of cloud instances/servers under this established preference: the official OpenAPI is the primary control channel, OpenCLI login console is auxiliary, and inside instances control happens via cloud assistant or SSH. This covers both questions about the control-channel setup and execution of cloud control tasks under this preference.

## Guidance
- Follow this channel order: official OpenAPI primary; OpenCLI login console auxiliary; inside instances use cloud assistant (云助手) or SSH.
- For paid operations (for example purchasing instances) or destructive operations (for example deleting instances): first verify permission (权限) and the price/quote (报价), then execute only after explicit user confirmation.
- Do not skip the permission and price verification, or the explicit user confirmation step, even when a request appears routine.
- Require current, explicit authorization and an available login state before any account or instance operation. Never handle verification codes or plaintext secrets, and do not carry over any access or permissions from a prior episode.

## Boundaries
- Only apply to cloud instance control matching this preference; do not generalize to unrelated automation or analysis domains.
- This skill grants no account access, credentials, or external permissions on its own.
- Do not apply this pattern while the user is correcting or iterating on the task.
