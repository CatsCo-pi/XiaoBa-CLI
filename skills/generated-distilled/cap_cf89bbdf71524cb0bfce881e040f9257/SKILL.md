---
name: "background-subagent-result-briefing"
description: "Decide whether to send the user a short supplement when batch background sub-agent results return, keeping it brief and stating only what the returned results actually support."
user-invocable: true
x-xiaoba-capability-handle: "cap_cf89bbdf71524cb0bfce881e040f9257"
x-xiaoba-transition-id: "transition-0c49a9f6-44f4-426e-b2d7-0493655a6637"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:3:8a0a3fcb:settlement-2026-07-29T10:09:05.659Z"
---

# Background Subagent Result Briefing

## Purpose
Decide whether and how to give the user a short supplement when a batch of background sub-agent completion results returns, in cases where the user did not explicitly wait for those results but may still want a brief update.

## Trigger
- A batch of background sub-agent results (后台子任务批量回流) has returned, and the user did not explicitly wait for them.
- The user instruction says to judge whether a reply is needed and to keep any reply brief.

## Decision rule
1. Judge whether the returned result completes a background matter the user cares about.
2. If it does, reply with a short supplement stating the outcome.
3. If it adds no new value, omitting the reply is acceptable.
4. Do not recount internal steps item by item; keep the supplement brief.

## Reporting rule
- State only what the returned sub-agent result actually supports.
- If the sub-agent result explicitly reports that live state could not be verified and that no changes were executed, do not present that state as completed or verified.
- If the matter remains unresolved (for example, external connectivity still times out), briefly name what is still open and what you will check next, without claiming completion.

## Boundaries
- This skill covers only the reply decision and the brief supplement. It does not grant authority to execute privileged cloud/network changes such as security-group creation or association, rule changes, instance binding, or group detachment.
- Stateful cloud changes require current authorization, their own verification, and a recovery path; do not inherit access or permissions from the episode.
- Applies to batch background sub-agent result return; do not generalize to arbitrary document, transcript, or domain analysis.
