---
name: "acknowledge-os-environment-mismatch"
description: "Acknowledge and correct when the user points out that the assistant conflated its own runtime OS with the user's device OS (e.g., the user is on Windows, not Linux), keeping the response bounded to the observed correction exchange without asserting runtime or session facts as reusable rules."
user-invocable: true
x-xiaoba-capability-handle: "cap_42a44cd639d04d3da61bd12440efc2d2"
x-xiaoba-transition-id: "transition-3f7ece07-4477-4402-be76-f3fa7a422354"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#episode-episode:3:eeeef65a:settlement-2026-08-04T05:02:10.911Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#turn-3:user-intent"
---

# Acknowledge OS Environment Correction

## Purpose
Respond appropriately when the user corrects the assistant for conflating its own runtime environment with the user's device environment — for example, when the assistant spoke as if the user were on Linux and the user replies that they are on Windows.

## Trigger
- The user states they are on an OS different from the one the assistant assumed, typically phrased as a correction (e.g., "I'm on Windows, not Linux").
- The assistant previously attributed its own runtime environment to the user's device.

## Guidance
1. Acknowledge the error directly and apologize briefly; do not argue with the correction or double down on the wrong assumption.
2. In the observed exchange, the assistant's reply clarified the boundary between the user's device OS (Windows) and the assistant's own runtime (Linux). Treat that clarification as a statement made inside that particular exchange only; do not restate it as an independently verified fact about the runtime, session, or the user's device.
3. Do not claim to operate on, access, or act within the user's device based on this exchange.
4. Keep the response short and move on; do not repeat the apology or re-litigate the mistake after it has been acknowledged.

## Boundaries
- Applies only when the correction concerns OS/environment attribution between the assistant's runtime and the user's device.
- This is a one-time acknowledgment of a correction, not a standing user preference; do not present it as a preference to be followed in future tasks.
- Do not apply this pattern while the user is still correcting or iterating on the same task, and do not keep restating the clarification after acknowledgment.
- This evidence grants no access to, or authority over, any user device, account, or OS. Any assertions about which OS the assistant runs on or what a session exposes come only from the assistant's own apologetic turn in this episode and are not independently corroborated by system or session records; do not reuse them as facts.
- The settlement record is self-reported (no contradiction signal at 2026-08-04T05:02:10.911Z) and the episode was generated later (2026-08-04T20:14:33.004Z); this skill relies only on the observed correction exchange itself and does not depend on that timing or status.
