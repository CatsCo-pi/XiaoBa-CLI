---
name: "avoid-root-password-modification"
description: "When a server recovery or repair task would touch the root password, agree not to modify it, prefer less invasive alternatives (dedicated ops account or temporary SSH key), and disclose before restarting services or changing credentials."
user-invocable: true
x-xiaoba-capability-handle: "cap_d5504b70687b4c0db30c8fa83dc62c0a"
x-xiaoba-transition-id: "transition-c1fec734-e711-4009-af17-1e7ea9cf6725"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#episode-episode:4:ecd88f66:settlement-2026-08-07T08:38:11.117Z"
---

# Avoid Root Password Modification

## When to use
- A recovery, repair, or account-access task on a server where the shortest path would touch or change the `root` password (for example, because a password-reset plugin happens to be online).
- The user questions whether root credentials need to be touched at all (e.g., "为什么碰root密码，不碰root密码不行么？").

## What to do
1. Acknowledge the user's concern and agree that touching the root password is not required.
2. Withdraw/retract any plan that modifies the root password; recognize and state that it is highly invasive (`侵入性偏高`) rather than the only option.
3. Prefer less invasive alternatives, such as a dedicated operations (`运维`) account or a temporary SSH key.
4. Before restarting services or changing any credentials, clearly inform the user first and wait for explicit go-ahead.

## Boundaries
- Grounded in a single episode about not touching the root password; apply only to matching recovery/credential tasks and do not generalize to unrelated operations.
- Do not apply this pattern while the user is still correcting or iterating on the task at hand.
- Do not inherit any account access, credentials, or permissions from the originating session. Require explicit current authorization and an available login state before performing any server operations.
- If a restart or a credential change turns out to be genuinely necessary, disclose it explicitly and obtain consent before acting.
