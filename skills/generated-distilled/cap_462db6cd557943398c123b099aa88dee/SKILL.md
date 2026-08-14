---
name: "reuse-ctyun-monitor-dashboard"
description: "When the user indicates a Tianyi Cloud (CTYUN) instance monitoring dashboard was already built (e.g., '有做过的'), reuse the existing V2 implementation in tools/ctyun-monitor-dashboard rather than rebuilding from scratch."
user-invocable: true
x-xiaoba-capability-handle: "cap_462db6cd557943398c123b099aa88dee"
x-xiaoba-transition-id: "transition-7aa5e810-33ba-474d-a236-a47547ac50de"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1288.jsonl#episode-episode:2:6863ad98:settlement-2026-08-04T14:39:26.372Z"
---

# Reuse Tianyi Cloud (CTYUN) Instance Monitoring Dashboard

## Trigger
- The user signals that a Tianyi Cloud (天翼云) instance monitoring dashboard has already been built, e.g., "你看看吧，有做过的" ("take a look, we've done this before").
- The user asks to reuse an existing implementation instead of building a new one.

## Action
- When the user indicates prior work exists, reuse the existing implementation rather than rebuilding from scratch.
- Locate the existing source at `tools/ctyun-monitor-dashboard`.
- Verify the implementation state with the project's tests before presenting it (9 tests were verified passing in the observed episode).

## Capability details (as evidenced)
- The existing implementation is the Tianyi Cloud instance monitoring dashboard V2.
- It covers CPU, memory, load, filesystem, and disk I/O metrics.
- Data collection order: official CTYUN API first, host collection as fallback.

## Boundaries
- Apply only when the task matches this same user-facing capability: reusing the existing Tianyi Cloud instance monitoring dashboard.
- Do not apply this pattern while the user is correcting or iterating on the task.
- This guidance derives from a single completed episode; do not extend it to other cloud platforms, other dashboards, or unverified implementations.
- Do not assume credentials, API access, or permissions beyond what the current task context explicitly authorizes.
