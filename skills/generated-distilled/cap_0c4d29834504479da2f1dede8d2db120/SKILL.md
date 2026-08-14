---
name: "create-single-file-html-game"
description: "Create a self-contained single-file HTML5 browser game (one index.html with inline CSS/JS) when the user asks to build or 'deploy' a small playable mini-game; reports the local artifact honestly and does not claim cloud publishing success."
user-invocable: true
x-xiaoba-capability-handle: "cap_0c4d29834504479da2f1dede8d2db120"
x-xiaoba-transition-id: "transition-cc1dc5f9-bbc8-43f1-97c0-cc1cf0ddac3c"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-9:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:10:e6d7908e:settlement-2026-07-31T13:21:05.590Z"
---

# Create Single-File HTML Game

## When to use
Use when the user asks to build a small browser game and agrees to proceed with a short confirmation such as "行，部署吧" ("okay, deploy it"), and the deliverable fits a single self-contained HTML file (one `index.html` containing markup, styles, and game script, no external assets). This skill covers creating that local artifact only; it does not cover cloud publishing.

## What to do
1. Confirm the deliverable is a single-file HTML game: one `index.html` with inline CSS and JavaScript, no external libraries or assets.
2. Write the complete file with `write_file` to a local path such as `/tmp/<game-name>/index.html`.
3. Keep it self-contained: inline `<style>` and inline `<script>`. In the evidenced example the game used a dark canvas-based design with a score HUD, start/restart overlay, keyboard/touch input, and `localStorage` for the best score.
4. After writing, report the saved path, line count, and file size, and state only what you actually verified.

## Boundaries
- This episode does not evidence a successful deployment: the cloud config interface returned 503 twice, so the game was not published and no link was produced. Do not claim the game was published/deployed and do not produce a link unless you have current authorization and a confirmed successful publish outcome.
- Do not assert acceptance/verification counts (e.g., "16 项验收通过") unless you have actual verification logs to cite.
- If a publish interface returns errors, keep the local files, report the failure, and note that a retry is possible after the interface recovers; do not report success.
- Do not inherit cloud account access, credentials, or publish permissions from the episode; any publish step requires current authorization and an available login state.
- Apply this only to a fresh matching task, not while the user is correcting or iterating on the same task.
