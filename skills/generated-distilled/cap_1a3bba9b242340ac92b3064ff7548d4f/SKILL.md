---
name: "catsco-page-appearance-spec"
description: "Correct and deliver CatsCo (app.catsco.cc) page appearance materials: a corrected dialogue-page icon preview (PNG) and an updated footer appearance spec document (Markdown). In the evidenced episode the corrected icon was observed to come from /catsco-brand-mark.webp rather than favicon.svg; that observation must be re-confirmed on each task, not treated as a fixed invariant."
user-invocable: true
x-xiaoba-capability-handle: "cap_1a3bba9b242340ac92b3064ff7548d4f"
x-xiaoba-transition-id: "transition-8cd6641e-77d1-47e7-bf0c-7ecc3f1d1ad8"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-25:delivery:send_file:call-id-3a85c43e3b46-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-25:delivery:send_file:call-id-f06e135a5d36-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:26:06997d9f:settlement-2026-08-04T07:13:40.015Z"
---

# CatsCo Page Appearance Spec Correction

## Purpose
Correct and deliver CatsCo (app.catsco.cc) page appearance materials when previously provided ones were wrong: a corrected dialogue (对话) page icon preview and an updated footer (页脚) appearance spec document.

## Trigger
- The user asks about CatsCo (app.catsco.cc) page appearance (e.g., references app.catsco.cc and asks to go get its page details) and expects corrected/updated appearance materials delivered back.

## Guidance
1. Treat the delivery as a correction of a prior spec: state explicitly what changed (for example, which source the actual dialogue-page icon comes from) alongside the corrected materials.
2. In the evidenced episode, the corrected dialogue-page icon was observed to come from `/catsco-brand-mark.webp` rather than `favicon.svg`. This is a single-episode, self-reported observation, not a verified invariant — re-confirm the actual asset source on each new task before delivering.
3. Deliver a real icon preview image (PNG) and the updated appearance spec document (Markdown) as the corrected artifacts.
4. Use fresh temporary file paths for the deliveries and re-resolve common directories after switching targets; do not reuse the episode's specific `/tmp` paths as fixed values.

## Boundaries
- Applies only to the evidenced CatsCo page appearance correction-and-delivery operation: dialogue page icon preview plus footer appearance spec.
- The `/catsco-brand-mark.webp` source is an episode observation and may change; re-verify on each task.
- The evidence contains only artifact deliveries; no crawling, scraping, credentials, account access, or other external side effects are implied.
- Do not extend to arbitrary page appearance specifications for other sites or domains.
