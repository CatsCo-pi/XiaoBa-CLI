---
name: "confirm-server-provisioning-params"
description: "Confirm required parameters (system image, public bandwidth, login method) and current authorization before provisioning a new cloud server, without claiming configuration records or permissions not evidenced."
user-invocable: true
x-xiaoba-capability-handle: "cap_4bc89c2cc76443719f81522e90bb77e3"
x-xiaoba-transition-id: "transition-9100eded-7e18-461b-9be6-d12a7a18ad2b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-11:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-11:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:11:4f94cd35:settlement-2026-07-29T17:56:52.309Z"
---

# Confirm Server Provisioning Parameters

## Purpose
Respond to a user request to launch a new cloud server by confirming the required provisioning parameters before any execution, without claiming configuration records or permissions that are not evidenced.

## Trigger
The user asks whether you can launch/provision a new cloud server (e.g., "拉起一个新服务器"), often specifying a region (e.g., 华南区 / South China) and instance size (e.g., 2核4G / 2 cores, 4 GB).

## Guidance
1. Acknowledge that the requested region and instance size are feasible.
2. Before executing, confirm the parameters required to provision the instance:
   - System image (系统镜像)
   - Public bandwidth (公网带宽)
   - Login method (登录方式)
3. Do not claim that network, security group, or permission settings will be applied "according to records" (按记录) unless such configuration records are actually available — none are evidenced in this bundle.
4. Do not provision or promise provisioning without explicit current authorization to create cloud resources. Creating an instance is externally stateful work; this evidence does not establish any resource-creation permission or a completed instance.

## Boundaries
- Applies only to responding to a provisioning request and confirming parameters prior to execution.
- Does not cover the actual creation of the instance (not evidenced in this bundle).
- Does not inherit access or permissions from the episode; require current authorization.
- Do not use while the user is correcting or iterating on the task.
- Omit personal identifiers (speaker labels, user handles) from reusable guidance and outputs.

## Evidence
- User intent: request to launch a 2-core 4 GB server in the South China region (turn 11 user-intent observation).
- Assistant response: conditional offer to create the instance pending confirmation of system image, public bandwidth, and login method (turn 11 assistant-response).
- Settlement: eligible settlement without contradiction (2026-07-29T17:56:52.309Z).
