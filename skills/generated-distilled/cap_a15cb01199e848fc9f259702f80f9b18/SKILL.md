---
name: "deliver-homepage-screenshots"
description: "Deliver the homepage desktop and mobile screenshots to the developer for review when a background visual-review subtask reports it found no readable screenshots, and give a brief user-facing follow-up without itemizing internal process."
user-invocable: true
x-xiaoba-capability-handle: "cap_a15cb01199e848fc9f259702f80f9b18"
x-xiaoba-transition-id: "transition-49ba3327-e8d7-4703-9a89-37d535e6da84"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1056.jsonl#turn-2:delivery:send_file:call-id-6c89260816a2-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1056.jsonl#turn-2:delivery:send_file:call-id-9a47c25e489e-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1056.jsonl#episode-episode:3:eac3827e:settlement-2026-07-29T04:57:52.044Z"
---

# Deliver Homepage Screenshots

## When to use
- A background subtask flow-back (批量回流) message reports that a visual review of the homepage desktop and mobile screenshots has completed, but the reviewing subagent found no readable homepage screenshots at review time.
- The user did not explicitly wait for these results, and any follow-up should be a brief supplement rather than a detailed report.

## What to do
1. Judge whether a reply adds value. If the result completes something the user cares about (here: the homepage desktop/mobile screenshots the user wants to review), give a short explanation; if there is no added value, you may skip replying.
2. Locate the actual rendered homepage screenshots (desktop and mobile variants) in the current review output. Re-resolve file paths for the current target; do not assume episode-specific paths persist across sessions.
3. Deliver both screenshots to the developer with descriptive display names, e.g. `CatsCo-首页-桌面版.png` (desktop) and `CatsCo-首页-手机版.png` (mobile).
4. If a local online preview is available, include its URL in the reply.
5. Keep the reply brief and user-facing. Do not itemize internal subagent process, and do not repeat internal subagent IDs, log paths, or tool metadata.

## Boundaries
- This skill covers delivering the homepage desktop/mobile screenshots for review, not performing the visual review itself. Do not claim visual-inspection findings the subagent could not produce (the subagent reported no readable screenshots at review time).
- Do not inherit the episode's local paths, preview URL, or subagent details as reusable defaults; re-resolve them for the current session and target.
- Do not use this pattern while the user is correcting or iterating on the task.
- Applies only when a new task matches the same user-facing capability evidenced here; it is derived from one completed turn and may not generalize beyond homepage screenshot delivery.
