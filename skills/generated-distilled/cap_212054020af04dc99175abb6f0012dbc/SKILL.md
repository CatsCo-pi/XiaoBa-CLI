---
name: "background-subtask-backflow-response"
description: "When background sub-agent results flow back without explicit user wait, judge whether to reply: per the user's stated preference, briefly note completed user-cared matters or stay silent on no-value results; never restate internal processes, and for a blocked result that adds no new evidence, reply with a single short line and defer to prior context without fabricating findings."
user-invocable: true
x-xiaoba-capability-handle: "cap_212054020af04dc99175abb6f0012dbc"
x-xiaoba-transition-id: "transition-5d0eafa3-03bb-44bd-b823-74a87359d309"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1150.jsonl#episode-episode:2:48f532a8:settlement-2026-07-30T11:53:21.269Z"
---

# Handle Background Sub-Agent Result Backflow

## When to use
Use when a batch of background sub-agent completion results flows back and the user did not explicitly wait for those results, asking you to judge whether and how to reply. Recognizable trigger: an incoming message framed as background sub-agent results (e.g., prefixed `[后台子任务批量回流]`) that carries a batch summary plus per-result summaries and an explicit request to decide whether to reply.

## Decision and reply rules
1. Apply the user's stated decision framework: if a result completes a background matter the user cares about, reply with a short note; if a result adds no new value, reply minimally or not at all. (This is the user's stated preference; the only outcome observed in evidence is the no-new-value case below.)
2. Never restate internal processes item by item. Do not enumerate each sub-agent's steps, task IDs, or intermediate details in your reply.
3. When a background result is a blocked review — for example, it reports that the required repository or code is not available locally and therefore yields no new evidence — do not fabricate, repeat, or re-derive findings. Reply with a single short line noting that this result adds no new evidence (the behavior observed in the evidenced case). If an earlier authoritative report is already present in the conversation context, defer to it rather than re-running the blocked review; do not assert the existence or details of any prior report beyond what the current context supports.
4. If more detail is genuinely needed, request the missing repository path or code mount instead of guessing or re-running the blocked review.

## Boundaries
- Applies only to this narrow backflow decision pattern; do not turn it into a broad reporting skill for arbitrary sub-agent work.
- Do not claim repository, server, or credential access beyond what is currently available; the evidence shows only deferring to prior context, not performing new access or re-reading servers.
- If the user is correcting or iterating on the underlying task, re-check the situation instead of applying this rule mechanically.
