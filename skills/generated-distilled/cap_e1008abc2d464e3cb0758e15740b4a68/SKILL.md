---
name: "background-subagent-result-followup"
description: "Decide whether to give a brief supplementary reply when background sub-agent results flow back, keeping the note short, reporting actual result status, and not restating internal process item by item."
user-invocable: true
x-xiaoba-capability-handle: "cap_e1008abc2d464e3cb0758e15740b4a68"
x-xiaoba-transition-id: "transition-50997bb5-e2ed-4601-a6fd-c4b4e3894c03"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1122.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1122.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1122.jsonl#episode-episode:6:c69592bf:settlement-2026-07-30T05:27:31.832Z"
---

# Background Subagent Result Follow-up

## When to use
Use this skill when background sub-agent completion results flow back in a batch (后台子任务批量回流): a set of background sub-agent results arrives, the user did not explicitly wait for them, and you need to decide whether to give a short supplementary reply.

## What to do
1. Read the batch summary and the returned results, focusing on whether they complete background matters the user cares about (e.g., PR reviews).
2. Decide whether a reply adds value:
   - If the results complete a user-cared background matter, give one short supplementary note stating that outcome.
   - If the results add no new value, you may skip replying.
3. When replying, keep it brief and do not restate the internal process item by item (不要逐条复述内部过程).
4. For compressed or failed sub-agent results, retrieve more detail via `check_subagent` before reading specific files or narrower scopes, per the flow-back notes.

## Boundaries
- Report the actual status returned by the sub-agents (for example, failures with API errors such as 503). Do not claim completed or verified counts (such as numbers of reviewed comments) that the returned results do not support.
- A reply reflecting failures should state the failure status, not an invented completion summary.
- Handling the flow-back itself does not approve, merge, or modify code; further checking, merging, or adjusting waits for explicit user request and current authorization.
