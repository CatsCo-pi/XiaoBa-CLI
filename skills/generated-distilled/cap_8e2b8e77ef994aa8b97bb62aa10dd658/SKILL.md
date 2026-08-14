---
name: "create-mobile-tetris-html"
description: "Create and deliver a mobile-playable Tetris game as a single self-contained HTML file (inline CSS and JavaScript) with canvas gameplay, mobile viewport and safe-area handling, on-screen touch buttons and swipe/tap gestures, keyboard controls, pause, scoring, and a high-score record, then send the file to the current chat."
user-invocable: true
x-xiaoba-capability-handle: "cap_8e2b8e77ef994aa8b97bb62aa10dd658"
x-xiaoba-transition-id: "transition-2a2e7632-008c-4fa2-9f48-39577f8e96ef"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_session_v2_catscompany_p2p_p2p_300_559_agent_usr559.jsonl#turn-1:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_session_v2_catscompany_p2p_p2p_300_559_agent_usr559.jsonl#turn-1:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_session_v2_catscompany_p2p_p2p_300_559_agent_usr559.jsonl#episode-episode:1:ef26be02:settlement-2026-08-10T19:46:05.280Z"
---

# Create Mobile-Playable Tetris (Single HTML File)

## Purpose
Build a Tetris game (俄罗斯方块) that is playable on a phone/mobile browser and deliver it to the user as one self-contained HTML file. The file must open directly in a mobile browser with no external dependencies.

## When to use
- Trigger: the user asks for a mobile-playable Tetris game, e.g., "帮我做一个手机上能玩的俄罗斯方块".
- Apply per request; do not reuse this guidance while the user is correcting or iterating on the same task.

## Input requirements
- One bounded deliverable: a single `index.html` with all markup, CSS, and JavaScript inline (no external files, images, or CDN links).
- Mobile-first document head: `<html lang="zh-CN">`, `utf-8` charset, and viewport meta `width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover`.

## Build guidance
1. Layout: centered mobile column (max width ~520px), `env(safe-area-inset)` padding, and `touch-action: none` / `user-select: none` on the body so touch gestures are not hijacked by the browser.
2. Styling: dark theme with CSS variables (deep navy background, cyan/pink/yellow accents, muted text) and a compact header with brand and score/stats boxes.
3. Gameplay: canvas-based rendering with a board, current piece, and next-piece preview, plus draw routines for the board and next piece.
4. Controls:
   - On-screen buttons for left/right/down/rotate/drop with pointerdown/pointerup handling and press-and-hold auto-repeat for left/right/down (e.g., ~230 ms delay, ~70 ms repeat).
   - Canvas gestures: swipe left/right to move, swipe down to soft-drop, quick tap (under ~300 ms without movement) to rotate.
   - Keyboard: arrow keys to move, Space to drop, P/Escape to toggle pause.
   - Auto-pause when the page becomes hidden (`visibilitychange`).
5. Features: scoring, pause/resume, and a high-score record; the delivery message tells the user these are supported.

## Delivery
- Write the file to a task-specific path under the working directory's temp area (e.g., `tmp/<user>-tetris/index.html`).
- Send the file to the current chat via `send_file` with a friendly Chinese filename (e.g., `手机俄罗斯方块.html`).
- Confirm to the user that it opens in a mobile browser and summarize the supported controls and features.

## Boundaries
- Applies only to a request matching the evidenced mobile-Tetris capability; do not extend to arbitrary mini-games or general web development.
- Delivery is direct local file creation and chat delivery; no credentials, accounts, or external publishing are involved, and none should be assumed.
- Functional playability is claimed in the delivery message but was not independently verified in the log evidence; the evidence confirms the file was written (96 lines, 13.94 KB) and sent successfully, and the episode settled with no contradiction.
