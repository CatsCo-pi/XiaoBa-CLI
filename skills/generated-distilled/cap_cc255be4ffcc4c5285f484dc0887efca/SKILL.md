---
name: "clarify-login-assistant"
description: "Clarify what the local “登录助手” (login assistant) means in this environment — a local program that supplies the SSH instance password (not a CAPTCHA or verification code) — and state its operational status and the conditional rule to ask the user when credential re-obtainment triggers a CAPTCHA."
user-invocable: true
x-xiaoba-capability-handle: "cap_cc255be4ffcc4c5285f484dc0887efca"
x-xiaoba-transition-id: "transition-4ee5c187-52b6-4e6e-a148-8399cd58a6f9"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#episode-episode:4:72ce0412:settlement-2026-07-30T04:01:23.989Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-4:user-intent"
---

# Clarify the "Login Assistant" (登录助手) Term

## Purpose
When the user asks what "登录助手" (login assistant) means, or why it is the current blocker, explain the term precisely and correct any confusion with a CAPTCHA or verification code.

## When to apply
- Apply when a new task matches this same user-facing capability: the user asks for clarification about the "登录助手" term or its blocking status in this environment.
- Do not reuse this pattern while the user is still correcting or iterating on the task.

## What to explain (bounded to the evidence)
- "登录助手" is a local program on this machine that supplies the instance password for SSH security. It is explicitly not a CAPTCHA or a verification code.
- If a previously used temporary login assistant has expired, the dashboard cannot log in automatically for data collection.
- If re-obtaining credentials triggers a CAPTCHA, ask the user for assistance at that point; do not bypass or resolve it independently.

## Boundaries
- This guidance only explains terminology and operational status. It does not authorize obtaining or using any credentials, and it inherits no access or permissions from the source episode.
- Do not handle passwords, tokens, verification codes, or plaintext secrets.
- Any actual credential operation requires explicit current authorization and an available login state; ask the user before proceeding.
