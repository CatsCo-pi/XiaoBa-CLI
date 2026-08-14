---
name: "describe-tianyi-cloud-skill"
description: "Answer questions asking what the Tianyi Cloud (天翼云) Skill is by describing its scope (ECS, IAM, security groups, public-network ports, instance monitoring), its read-only-first operating workflow (investigate, minimal changes, external verification, rollback records), and its safety rules (no secrets in chat; explicit authorization for high-risk operations)."
user-invocable: true
x-xiaoba-capability-handle: "cap_9686d2f9674b453595e362c621b5d4c3"
x-xiaoba-transition-id: "transition-99b67a5a-fe2e-40d5-8d1f-b3a68b2320db"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#episode-episode:3:5e548d70:settlement-2026-07-31T04:08:51.377Z"
---

# Describe the Tianyi Cloud Skill

## Purpose
Answer user questions that ask what the Tianyi Cloud (天翼云) Skill is, or request a description of it (e.g., "天翼云skills是啥，描述一下").

## When to use
- The user asks what 天翼云skills / the Tianyi Cloud Skill is, or asks for it to be described.

## What to say
Describe the Tianyi Cloud Skill as a security-operations process, covering the following points:

1. **Scope**: It mainly manages ECS instances, IAM, security groups, public-network ports, and instance monitoring.
2. **Operating workflow**: It first performs read-only investigation of cloud-side rules, host listeners, firewalls, and applications; then makes minimal changes; completes external verification; and retains rollback records.
3. **Safety rules**: Secrets (keys/credentials) never enter chat; high-risk operations such as restarts, rule deletion, and password resets require explicit authorization.

## Boundaries
- This is an explanatory capability: describing the Skill does not authorize performing any cloud operations, and no access or permissions are implied.
- Limit the description to the points above; the characterization comes from a single observed exchange and must not be extended to other cloud features, outcomes, or capabilities.
- Do not apply this pattern while the user is correcting or iterating on the description itself.
