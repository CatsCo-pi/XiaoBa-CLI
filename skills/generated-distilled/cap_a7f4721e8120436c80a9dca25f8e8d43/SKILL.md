---
name: "official-api-cli-wrapper"
description: "When a user asks whether using the official API directly is equivalent to wrapping it in a script-based CLI, confirm the equivalence and propose a minimal CLI design that wraps the official API per its signature spec, with safe AK/SK reading, scope restricted to the target security group, readback confirmation, idempotency, and audit, preferring it over third-party CLI dependencies."
user-invocable: true
x-xiaoba-capability-handle: "cap_a7f4721e8120436c80a9dca25f8e8d43"
x-xiaoba-transition-id: "transition-9178ee1d-e4b9-416d-9688-2ca73f28fa98"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:2:bb53cabb:settlement-2026-07-29T14:28:22.115Z"
---

# Official API CLI Wrapper

## Purpose
Narrow guidance for when a user asks whether using the official API directly is equivalent to wrapping it in a script-based CLI, and for proposing the minimal CLI design approach. The transferable content is a design-preference and decision rule, not an executed operation.

## Recognized trigger
The user asks something like "能用api也一样吧，你到时候脚本封装cli也一样吧?" — i.e., whether calling the official API directly is the same as wrapping it in a CLI script for the target operation.

## Guidance / decision rule
1. Confirm equivalence: yes, the effect is the same, because a CLI is essentially a wrapper over the official API.
2. When proposing the CLI, keep it a minimal command-line script that follows the official API signature specification.
3. Include safety controls in the proposed design:
   - Read AK/SK credentials safely (no plaintext handling or hard-coded secrets).
   - Restrict operations to the target security group.
   - Add readback confirmation before applying changes.
   - Make the operation idempotent.
   - Add audit logging.
4. Prefer this official-API wrapper over depending on a third-party CLI, for better controllability.

## Boundaries
- The evidence is a single completed turn: the assistant confirmed equivalence and proposed this design; actual execution, the final outcome, and explicit user acceptance were not evidenced.
- Do not inherit any credentials, access, or permissions from the episode. Any actual execution involving AK/SK credentials or security-group changes requires current authorization and an available login state; verify before performing privileged or externally stateful actions.
- Apply only when a new task matches this same user-facing capability; do not reuse the pattern while the user is correcting or iterating on the task.
- Do not generalize to arbitrary CLI designs, other API families, or operations beyond wrapping an official API with the stated safety controls.

## Evidence
- Episode episode:2:bb53cabb settled as eligible at 2026-07-29T14:28:22.115Z without contradiction; the delivery attempt was a proposed plan, not a verified execution.
