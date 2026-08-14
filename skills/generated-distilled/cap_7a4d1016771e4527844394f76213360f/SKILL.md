---
name: "sync-ctyun-monitor-dashboard-artifact"
description: "Sync the ctyun monitor dashboard static snapshot HTML into the publication-input directory of the artifact workspace when a user asks whether the artifact was synced to artifacts."
user-invocable: true
x-xiaoba-capability-handle: "cap_7a4d1016771e4527844394f76213360f"
x-xiaoba-transition-id: "transition-2c4a0c75-419f-44b9-912a-b2735b64ebb6"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-09/catscompany_cc_group_grp_1288.jsonl#turn-3:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-09/catscompany_cc_group_grp_1288.jsonl#episode-episode:3:4fbc3675:settlement-2026-08-09T04:44:32.834Z"
---

# Sync ctyun monitor dashboard artifact snapshot

## When to use
Use when a user (e.g., 布鲁斯/Bruce) asks whether the ctyun monitor dashboard artifact was synced to artifacts (for example: "你没同步到artifacts么" / "didn't you sync to artifacts?"), and the expected work is to update the publication input of the ctyun-monitor-dashboard artifact.

## What to do
1. Write the static snapshot dashboard page as `index.html` into the publication-input directory of the ctyun monitor dashboard artifact workspace, e.g. `/opt/xiaoba-cli/work/cloud-html-artifact/ctyun-monitor-dashboard-artifact-<YYYYMMDD>/publication-input/index.html`.
2. The page is a static, desensitized snapshot captured at publication time (in the observed episode: status of 22 instances); it is NOT a real-time monitoring board. The HTML should label itself accordingly (e.g., "发布时静态快照（已脱敏）… 非实时监控").
3. The page references companion assets (`styles.css`, `assets/...`, `app.js`) and loads a snapshot at page load time; keep those references intact rather than inlining or replacing them.
4. Confirm to the user that the artifact has been synced. If a public URL is given, describe the public version as a static snapshot of the instances at publication time, not a live dashboard.
5. Only report that the artifact "passed online verification" if verification was actually observed or evidenced; a mere file write does not constitute online verification.

## Boundaries
- Apply only when a new task matches this same user-facing capability: syncing the ctyun monitor dashboard static snapshot artifact.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- Do not generalize to arbitrary dashboards, arbitrary artifact deliveries, or real-time monitoring.
- File writes here target the agent's own local filesystem under `/opt/xiaoba-cli`; do not assume permission to write to other paths or to external systems, and do not inherit access or credentials from the episode.

## Risks
- Derived from one completed turn; behavior may not generalize beyond syncing the ctyun monitor dashboard snapshot artifact.
- The observed evidence shows only the file write; claims about online verification or live status are not corroborated and must not be asserted.
