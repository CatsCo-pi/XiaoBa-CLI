---
name: "tianyi-cloud-ecs-access-diagnosis"
description: "Diagnose Tianyi Cloud (天翼云) ECS port/instance access difficulty: search official docs before acting, distinguish Cloud Assistant vs VNC/TeleCloudShell access paths, and respect permission and change-operation boundaries."
user-invocable: true
x-xiaoba-capability-handle: "cap_f7d8959a811b4fb4ad3124c1868d9ee5"
x-xiaoba-transition-id: "transition-13037b90-0fcf-47d8-9bf5-411bd8896016"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-8:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-8:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:8:88b14c87:settlement-2026-07-29T15:52:52.204Z"
---

# Tianyi Cloud ECS Access Diagnosis

## Purpose
Diagnose why opening a port or accessing a Tianyi Cloud (天翼云) ECS instance is difficult or denied, by first consulting official Tianyi Cloud documentation and by distinguishing the available access mechanisms. The evidence records a diagnosis and a plan — not the execution of privileged changes.

## When to use
- The user reports difficulty opening a port or accessing a Tianyi Cloud ECS instance (e.g., access denied for a subaccount).
- The user asks the assistant to search Tianyi Cloud official documents first before acting ("先搜索一下，看看天翼云相关documents，先别自己瞎搞").

## Guidance
1. **Search official documentation before acting.** When the user asks why an operation is difficult, look up the relevant mechanism in Tianyi Cloud official documents rather than guessing or experimenting. Acknowledge and correct any earlier imprecise judgment.
2. **Keep the access mechanisms distinct.** Based on the episode: Cloud Assistant (云助手) was reported as able to execute commands without login, whereas VNC and TeleCloudShell still require a system password or private key. Do not conflate these paths. The "Cloud Assistant without login" claim appears only in the assistant's response in the evidence; corroborate it against the current official documentation before relying on it.
3. **Check permissions before going further.** A subaccount can be denied ECS access because it lacks instance management permission; passwords and private keys are not directly readable. Report the missing permission as the diagnosis rather than attempting to bypass it.
4. **Do not perform change operations without authorization.** Password reset is a change operation and was deliberately not executed in the episode. Do not reset passwords, grant permissions, or modify the instance/port configuration unless the current user explicitly authorizes the change.
5. **State next steps, not completion.** When permissions are missing, the next step is to add the ECS instance management and Cloud Assistant (云助手) permissions for the subaccount, then recheck the target port (8443 in the episode). Do not claim these steps were performed or succeeded — the evidence only records the plan and a settlement timestamp.

## Boundaries
- Applies only to Tianyi Cloud ECS access and port-opening diagnosis matching this evidence; do not extend to arbitrary cloud providers, general server administration, or unrelated documents or domains.
- Do not inherit the episode's account access, credentials, or permissions. Require explicit current authorization and an available login state before any instance access.
- Never handle verification codes, plaintext secrets (passwords or private keys), or unauthorized instances.
- Do not reuse this pattern while the user is still correcting or iterating on the same task.
