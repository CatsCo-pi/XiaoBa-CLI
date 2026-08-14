---
name: "create-single-file-html-minigame"
description: "Create and deliver a small self-contained HTML5 mini-game as a single index.html file (inline markup, CSS, and JS) with canvas gameplay, keyboard and touch/pointer controls, and a published artifact link, per the evidenced local artifact-delivery workflow."
user-invocable: true
x-xiaoba-capability-handle: "cap_010917d5ac8f4ffdb1efea27f1feb909"
x-xiaoba-transition-id: "transition-250b64c7-3fe6-4d5b-b69b-7a1f02a52ce5"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-3:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:3:3e7db762:settlement-2026-08-04T05:19:26.719Z"
---

# Create a Single-File HTML Mini-Game

## When to use
Use this guidance when a user asks you to create or publish a small game (e.g., in Chinese: "发布一个小游戏", "做一个游戏") and the expected deliverable is a self-contained browser game. The evidenced pattern is a single-file HTML5 arcade game delivered as one `index.html` with no external assets or build step.

Do **not** use this guidance for:
- Iterating on or correcting a game the user is still actively revising (that is a different loop, not a fresh delivery).
- Building multi-file projects, frameworks, server backends, or anything beyond a single self-contained HTML page.
- Invoking an existing publishing Skill by name — the identity of any "this skill" referenced by the user is not established by the underlying evidence; treat the task as a direct artifact-delivery request.

## Input requirements
- A clear request to create/publish a small game (the observed request: "现在用这个skill发布一个小游戏").
- The game must be expressible as a single HTML file (markup + CSS + JS inline, `<!doctype html>` with `lang`, `<meta charset>`, and mobile `viewport` meta).
- A writable local output path on the current tool target (observed: `/tmp/neon-dodge-game/index.html` on the developer local computer, cwd `/opt/xiaoba-cli`). Do not assume any broader host, filesystem, or deployment privileges beyond the current target and path scope.

## How to build the game (evidenced pattern)
1. Write a single `index.html` containing everything inline — no external stylesheets, scripts, fonts, or images.
2. Use a dark visual theme (the observed artifact used a dark color scheme with neon-style accents and a radial gradient background).
3. Render gameplay on a `<canvas>` sized responsively, e.g., `width:min(94vw,500px);height:min(76vh,680px)`, with `touch-action:none` so touch input works on mobile.
4. Provide controls appropriate to the genre:
   - Keyboard: arrow keys for movement.
   - Pointer/touch: `pointermove` and `pointerdown` events mapped to canvas coordinates, with `setPointerCapture` on pointer down.
5. Structure the page as: a fixed top HUD (score badge), a start/end overlay panel with title, description, and a restart button that toggles a `hidden` class, and the canvas.
6. Include core game loop logic in a `requestAnimationFrame` tick with delta-time scaling; end the game on collision, show the final score, and persist the best score (the observed artifact used `localStorage`).
7. Write the file with `write_file` at the chosen local path; confirm the tool reports success (the observed write reported 24 lines, ~5.99 KB).

## After writing
- Verify the write succeeded (file path, line count, size reported by the tool).
- Present the published artifact link to the user (the observed delivery referenced an artifacts URL of the form `https://…/artifacts/<game-slug>/latest/`). Only state a URL that is actually returned/available in the current session; do not fabricate acceptance results.
- Do **not** claim desktop/mobile acceptance passed unless you have separate verification evidence in the current session — the observed "桌面与手机验收均通过" claim was not corroborated by completion/settlement evidence.

## Boundaries
- This guidance is derived from one completed delivery episode; it may not generalize to other game types, genres, or publishing contexts.
- Keep the scope to the locally writable target and path scope given at execution time.
- If the user refers to a specific existing Skill, do not guess or import it; referenced skills were not evidenced for this episode.
