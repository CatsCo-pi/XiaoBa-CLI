---
name: "background-subtask-batch-followup"
description: "Judge whether a brief supplementary user reply is needed when background sub-agent results return in a batch without explicit user waiting: reply briefly only when the results complete a user-cared background matter, otherwise no supplement, and never repeat internal processes verbatim."
user-invocable: true
x-xiaoba-capability-handle: "cap_0f2e9aff3dba4e6ebf3c41cfe2d38dd8"
x-xiaoba-transition-id: "transition-ea044a00-a42e-4c94-8093-af55d8776cbc"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1379.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1379.jsonl#episode-episode:2:32e7001c:settlement-2026-08-07T05:45:18.681Z"
---

# Background Subtask Batch Follow-up

## Capability
Decide whether a brief supplementary reply to the user is warranted when a batch of background sub-agent results returns and the user did not explicitly wait for those results.

## Trigger
- A batch of background sub-agent completion results is returned (e.g., read-only research or review tasks).
- The user did not explicitly wait for these results, but a short supplement may be expected.
- The instruction is to judge whether a reply is needed, and not to repeat internal processes verbatim.

## Decision rules (evidence-based)
1. Reply briefly only if the returned results complete a background matter the user cares about; state what completed in one short line.
2. If the results add no new value — e.g., read-only results that introduce no new blockers and no changes to already-submitted work — no supplementary reply is needed; it is acceptable to state that no supplement is required.
3. Do not enumerate internal sub-agent process steps item by item.
4. When more detail is needed, first look up details via check_subagent (or the equivalent detail mechanism) before re-reading full files or widening scope — especially when the returned result is a compressed summary (e.g., the sub-agent hit its round budget).

## Observed example
A read-only sub-agent review of OpenAI/Anthropic wire behavior completed but was returned as a compressed summary (the sub-agent reached its 12-round budget). The result introduced no new blockers or modifications to already-submitted work, so the correct action was: no supplement needed; the already-submitted PR state remained unchanged.

## Boundaries
- Apply only when a new task matches this capability: batch-returned background sub-agent results with a reply-judgment request.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- Derived from a single completed turn; keep scope narrow and do not generalize to arbitrary agent orchestration, generic reporting, or unrelated reply styles.
- Do not inherit the episode's access, permissions, or repository state; treat each occurrence independently.
