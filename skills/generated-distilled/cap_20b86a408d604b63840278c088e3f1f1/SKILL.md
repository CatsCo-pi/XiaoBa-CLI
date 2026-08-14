---
name: "open-instance-tcp-port-range"
description: "When a user asks to open a range of TCP ports on a cloud instance for app deployment, propose modifying only the target instance's dedicated security group and confirm the source scope (0.0.0.0/0 vs. the user's public IP) before applying the change."
user-invocable: true
x-xiaoba-capability-handle: "cap_20b86a408d604b63840278c088e3f1f1"
x-xiaoba-transition-id: "transition-f2e8d5ec-2e42-4954-9cd6-47a991383b17"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-10:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:10:7a9c466a:settlement-2026-07-29T11:25:05.232Z"
---

# Open TCP Port Range on Instance Security Group

## When to use
Use when a user asks to open a range of TCP ports on a cloud instance for application deployment (for example: "open several ports 19990–20000 so I can deploy an app"). This skill covers the confirmation step that must happen before the security group change is applied.

## What to do
1. Agree to the request, but scope the change to the target instance's **dedicated security group only** — do not modify other or global security groups.
2. Before applying the change, ask the user to confirm both:
   - the exact TCP range and port count (e.g., TCP 19990–20000 inclusive = 11 ports), and
   - the source scope: all networks (`0.0.0.0/0`) or restricted to the user's public IP.
3. State the exposure implication: opening the range to `0.0.0.0/0` exposes the instance publicly.
4. Do not apply the security group change until the user has confirmed the source scope.

## Boundaries
- This guidance reflects one completed turn; in the evidence the source-scope question was asked but not yet answered. Do not assume a default source (`0.0.0.0/0` vs. public IP).
- Do not inherit instance access or cloud permissions from the episode. Require current authorization and an available login state before performing any change.
- Apply only when a new task matches this user-facing capability; do not reuse the pattern while the user is correcting or iterating on the task.
