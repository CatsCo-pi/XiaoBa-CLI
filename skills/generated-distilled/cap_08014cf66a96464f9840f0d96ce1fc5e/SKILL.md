---
name: "clarify-region-monitoring-collection"
description: "When a user asks whether a region previously ran monitoring collection despite the official monitoring API being unavailable, clarifies that 'region cannot use that API' is too broad: the official API may be unavailable while a prior single-machine read-only collection path (guest_local instance collecting system metrics, systemd, and logs) did run through."
user-invocable: true
x-xiaoba-capability-handle: "cap_08014cf66a96464f9840f0d96ce1fc5e"
x-xiaoba-transition-id: "transition-e188cb8a-f4d7-4533-a989-1b442ecdc7aa"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-09/catscompany_cc_group_grp_1288.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-09/catscompany_cc_group_grp_1288.jsonl#episode-episode:6:40474671:settlement-2026-08-09T06:38:34.725Z"
---

# clarify-region-monitoring-collection

## When to use

Use when a user asks whether a region previously ran a monitoring collection in a context where the official monitoring API is said to be unavailable — for example: "我知道广州和菲律宾不能用那套api，但是之前菲律宾不是跑通过么？" (I know Guangzhou and the Philippines can't use that API, but didn't the Philippines run through before?).

## What to do

1. Treat "region cannot use that API" as an overbroad claim. Separate two distinct facts:
   - **Official monitoring API availability** for the region, and
   - **Prior collection history** — whether a single-machine collection path already ran successfully there.
2. Confirm the prior run: yes, the region previously ran through, but via a collection path that is **not** the official monitoring API.
3. Describe the path: `guest_local` instance, **read-only collection**, reading **system metrics, systemd state, and logs**. The episode names instance `ecm-1bd6` — this is an assertion from the conversation, not independently verified from the underlying logs, so do not present it as a confirmed fact.
4. Restate the precise conclusion: "the official monitoring API is unavailable for the region, but a single-machine read-only collection path has run through before."

## Boundaries

- Apply only to questions matching this capability (prior monitoring collection in a region where the official monitoring API is unavailable). Do not generalize to arbitrary API-availability questions, other infrastructure, or other domains.
- Do not apply while the user is correcting or iterating on the same task.
- Do not assert which specific API is meant, whether the official API is currently unavailable, or details about any region beyond what the episode states — the identity of "那套api" and current API status are not defined in the evidence.
- Do not inherit access to instances, logs, or credentials. Any actual collection or log reading requires explicit current authorization.
- This pattern is derived from one completed AgentTurn and is intentionally narrow; it may not generalize beyond the bounded evidence.

## Evidence

- Completion: `/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-09/catscompany_cc_group_grp_1288.jsonl#turn-5:assistant-response`
- Settlement: `/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-09/catscompany_cc_group_grp_1288.jsonl#episode-episode:6:40474671:settlement-2026-08-09T06:38:34.725Z`
