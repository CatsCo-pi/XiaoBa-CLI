---
name: "report-service-restart-queue-status"
description: "Report the current status of a pending service-restart and retry-queue digestion situation when the user asks how things stand, and recommend next steps pending explicit user authorization."
user-invocable: true
x-xiaoba-capability-handle: "cap_eb14e44c3ed84b74a37092db08451f87"
x-xiaoba-transition-id: "transition-dd379316-717d-4d20-87fd-afc502ddb2ed"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#episode-episode:1:1bfbc32d:settlement-2026-08-03T05:12:08.117Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#turn-1:user-intent"
---

# Report Pending Service-Restart and Retry-Queue Status

## When to use
Use when the user asks for the current situation of a pending service restart and its retry-queue / scanning-recovery state (e.g., "那现在情况如何" / "how's the situation now"). Do not reuse this pattern while the user is correcting or iterating on the same task, and do not extend it to unrelated operations.

## What to report
Report the current state concisely across these dimensions, obtaining live values from the system at execution time. The parenthesized values are examples from the single observed episode, not reusable constants:
1. Whether the service has been restarted since the last update (observed episode: still not restarted).
2. Whether the historical retry count has decreased (observed episode: 181 historical retries unchanged).
3. Whether new auth failures (401s) have appeared after the last reported cutoff date (observed episode: none after 2026-08-02).
4. Whether normal scanning has resumed (observed episode: resumed).
5. Per-group processing progress and any blocking issue. In the observed episode, grp_1170 processed 8 turns but hit an oversized line, so no trackable episode was formed and no new Skill was created; treat these as illustrative episode facts to be refreshed from the live system at execution time. In particular, "no new Skill was created" is an episode fact, not a reusable constant, and counts/identifiers must not be hard-coded.
6. Recommended next step and its authorization status (observed episode: restart the service and observe queue digestion, awaiting user authorization).

## Boundaries
- Report status and recommend only; do not restart the service, change configuration, or alter any system state without explicit user authorization from the current request.
- Do not hard-code episode-specific numbers (e.g., 181 retries), dates (2026-08-02), or group identifiers (grp_1170) as reusable constants; refresh all values from the live system at execution time.
- Do not claim that new episodes, retries, or Skills exist unless verified at execution time.
- Do not claim completion of the restart, queue digestion, or any other outcome that the fixed evidence does not support.
- This pattern is provisional: it derives from a single completed AgentTurn whose settlement was recorded without explicit user acceptance in the fixed evidence. Keep the pattern narrow and bounded to this status-report scenario until further evidence confirms it.
