---
name: "create-plane-shooter-game"
description: "Builds and delivers a self-contained single-file HTML5 canvas plane-shooter (打飞机) game when the user asks to create one, including local file delivery and safe reporting of publish/verification status."
user-invocable: true
x-xiaoba-capability-handle: "cap_68b3505863bb42629583071560df2422"
x-xiaoba-transition-id: "transition-4c8eec1b-0e7b-4848-b1f2-4f613524958b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#turn-1:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#episode-episode:1:80dc91cc:settlement-2026-08-03T04:17:47.264Z"
---

# Create a Plane-Shooter (打飞机) Game as a Single HTML5 File

## When to use
Use when the user asks to create a plane-shooter / "打飞机" style web game — typically phrased in Chinese such as "做个打飞机的，发布" ("make a plane shooter and deliver it") — and expects a playable result they can open in a browser.

## Boundaries
- Applies to vertical-scrolling plane-shooter games delivered as a single self-contained HTML file (HTML + CSS + JS inline). Do not extend to other game genres, multi-file projects, or general web-app scaffolding without additional evidence.
- The evidence covers one completed delivery; keep reuse narrow and do not overgeneralize.
- Do not reuse this pattern while the user is actively correcting or iterating on the same task.
- The episode's asserted publication URL and "16 项验收" (16 acceptance checks) claim were not independently corroborated. Do not assert that the game is published online or that checks passed unless you actually verify it; report only the local file path and what was performed.

## Guidance
1. Confirm the intent: a plane-shooter web game, delivered as one self-contained `index.html` that runs by opening it directly in a browser.
2. Build the file with the evidenced structure:
   - `<meta charset="utf-8">`, a viewport meta for mobile, `lang="zh-CN"` and a Chinese title (e.g., "星际突击队") when the user writes in Chinese.
   - A centered game container with a dark space-gradient background, neon accent border, rounded corners, and `touch-action:none` for mobile input; no external assets or network dependencies.
   - A `<canvas>` used for all rendering.
   - A HUD overlay (e.g., SCORE) with an accent color and glow, positioned above the canvas.
   - A start overlay with the game title, a short tip/instructions, and a start button; hidden once play begins.
   - Game mechanics in JavaScript: a downward-scrolling starfield; a player ship (triangle) controlled by pointer/keyboard; upward-firing shots; enemies spawning from the top and descending; collision detection between shots/enemies and enemy/player; score increment; and a game-over ("end") path with restart.
   - A `requestAnimationFrame` game loop with delta-time clamping (e.g., `Math.min(dt, 0.04)`).
3. Deliver by writing the single file to a local path with `write_file` (e.g., `/tmp/<game-name>/index.html`), then report the local path and file size. Keep everything inline so the file is directly openable.
4. If the user asked to publish/deliver ("发布"), state only that the file was created and where; do not claim external publication or acceptance results without actual verification evidence.
