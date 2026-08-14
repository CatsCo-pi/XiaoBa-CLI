---
name: "summarize-background-subtask-results"
description: "Decide whether to send a brief user-facing supplement when background sub-agent results return, and when one is warranted, confirm the value-add conclusion concisely without reciting internal process or guessing unverified interface contracts."
user-invocable: true
x-xiaoba-capability-handle: "cap_60499a2f98bd45638d6377dfc17b6d4a"
x-xiaoba-transition-id: "transition-bf6f9876-26e2-4288-8634-5a62e19ce03a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-5:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#episode-episode:5:ba2d26f8:settlement-2026-07-30T07:22:07.711Z"
---

# Summarize Background Subtask Results

## When to use
Use when a batch of background sub-agent completion results has flowed back and the user did not explicitly wait for them, and you must judge whether to send a brief user-facing supplement based on those results.

## Guidance

1. **Decide whether a reply adds value.** If a completed background result advances or resolves a background matter the user cares about, send a short supplement confirming the outcome. If it adds no new value to the user, you may skip the reply. Do not recite internal process or enumerate sub-agent steps item by item.

2. **When the result concludes "insufficient evidence" for an unverified external interface, state that plainly.** If a read-only verification found no verifiable official API contract (e.g., an ECS instance-listing OpenAPI), do not guess the interface's domain, HTTP method, URI, required or pagination parameters, or response fields. Do not treat console-derived asset names, states, or IP addresses, or a separately confirmed monitoring API, as evidence of an asset-inventory API contract. State only what the background result actually verified.

3. **Keep next-step claims to what the result supports.** Do not carry forward episode-specific access or authentication steps (e.g., a mobile-number and SMS-code login requirement) as reusable defaults unless the background result separately substantiates them.

4. **If more detail is needed later, inspect the sub-agent result first**, then read only the necessary file or a narrower range, rather than re-reading or restating the full background result.

## Boundaries
- Applies only to the batch-return scenario of deciding whether a brief user supplement is warranted; it is not a general cloud-inventory or API-verification skill.
- Do not reuse while the user is correcting or iterating on the task.
- This skill reflects a single completed episode; its verification was delivery completion without contradiction, not independent validation of the technical conclusion, so keep claims narrow to the evidence at hand.
