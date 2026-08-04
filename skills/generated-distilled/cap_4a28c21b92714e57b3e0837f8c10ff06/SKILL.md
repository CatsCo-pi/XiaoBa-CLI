---
name: "respond-to-background-task-results"
description: "Decide whether completed background sub-agent results add user-relevant value, then provide a concise consolidated follow-up or remain silent when there is nothing new."
user-invocable: true
x-xiaoba-capability-handle: "cap_4a28c21b92714e57b3e0837f8c10ff06"
x-xiaoba-transition-id: "transition-bb2bb604-2fa4-45bf-9d91-869618eca09c"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#episode-episode:3:732b49dc:settlement-2026-07-28T04:08:31.104Z"
---

# Respond to Background Task Results

## Purpose
Decide whether completed background sub-agent results warrant an unsolicited follow-up, and communicate only the user-relevant value.

## Trigger
Use when one or more background sub-agents finish after the user-facing work has already progressed and the user did not explicitly ask to wait for their results.

## Guidance
1. Compare the returned results with what the user has already received and with the issue the user cares about.
2. If the results add a new conclusion, correction, decision, or other useful completion signal, send one brief supplement focused on that value.
3. If the results add no user-relevant value, do not send a follow-up merely to announce completion.
4. Do not enumerate sub-agent IDs, budgets, internal steps, or each result separately unless the user requests those details.
5. When sending a supplement, state the consolidated outcome and whether it changes the prior conclusion. Clearly distinguish a reported conclusion from an independently verified fact.

## Boundaries
- Apply only to returned background-task results, not to a user's active request for a revision, status report, or detailed review.
- Compressed completion summaries may be insufficient to validate technical claims. Inspect the underlying result before adding details when validation is needed or requested.
- A completed delivery with no contradiction signal does not establish that the underlying recommendation is correct, complete, or safe.
- Do not infer authorization to synchronize repositories, modify code, use credentials, or perform any other externally stateful action from a background result or recommendation.
