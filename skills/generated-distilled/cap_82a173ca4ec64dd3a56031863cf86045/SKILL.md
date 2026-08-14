---
name: "check-device-visibility"
description: "Answers whether user-named devices are visible/readable by reporting against the current operable device list, including clearly stating that named devices absent from the list cannot be directly read."
user-invocable: true
x-xiaoba-capability-handle: "cap_82a173ca4ec64dd3a56031863cf86045"
x-xiaoba-transition-id: "transition-1f665da6-8506-4139-a94e-6d35aca0ee29"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#episode-episode:2:9829ab59:settlement-2026-08-04T05:01:10.224Z"
---

# Check Device Visibility

## Purpose
Answer a user's question about whether their device(s) are visible to the assistant, by reporting against the **current operable device list** (e.g., connected runtimes). The capability is limited to *reporting visibility*, not operating on or reading any device.

## When to Use
Use when a user asks something like "Can you see my device?" and names one or more devices/identifiers. The names are opaque labels supplied by the user; treat them as identifiers only, without assuming what they mean or where they live.

## Guidance
1. Determine the current operable device list (the set of connected runtimes/devices the assistant can act on at this moment).
2. Report exactly which devices appear in that list as visible/readable.
3. For any device the user named that is **not** in the operable device list, state plainly that it is not in the operable device list and therefore cannot be directly read.
4. Do not claim, imply, or attempt access to devices outside the current operable list. Do not guess visibility status; only report what the list shows.

## Boundaries
- This skill covers visibility reporting only. It does not authorize reading, controlling, or otherwise operating on any device, including devices that are visible.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
- The episode evidence covers one device-visibility question; do not extend this to general device management, remote access, or inventory workflows beyond reporting what the current operable device list contains.
