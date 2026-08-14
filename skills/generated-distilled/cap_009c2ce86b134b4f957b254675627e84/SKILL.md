---
name: "video-preview-support-research"
description: "Research and plan how a web chat/messaging repo can preview videos (MP4) inline in messages like GIFs and photos, reusing the existing file attachment block and preview panel instead of adding a new message type."
user-invocable: true
x-xiaoba-capability-handle: "cap_009c2ce86b134b4f957b254675627e84"
x-xiaoba-transition-id: "transition-ba854a37-fb8d-466a-bfc6-7e1c70a5bcb1"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-11:delivery:write_file:call-id-ad73acafef24-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-11:delivery:write_file:call-id-7ecf823aa6c6-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-11:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:11:8e074092:settlement-2026-07-27T11:18:06.918Z"
---

# Research Video Preview Support for a Web Chat Repo

## When to use
Use this when a user asks to **research and plan** how to make a web chat/messaging repository preview videos (e.g., MP4) inline in messages, in the same way GIFs and photos are previewed — e.g., "那你现在开始调研和思考如何让这个repo支持视频预览就像预览gif和照片一样". The task is investigation and a plan, not necessarily implementation.

## Inputs to confirm first
- Identify the repository and its current message attachment model: files are uploaded through the ordinary file input (no accept restriction) and attached as a `file` content block whose payload carries `url`, `name`, `size`, `mime_type`.
- Confirm the current behavior: videos can be uploaded but are served/downloaded as attachment files (non-PDF files declared as attachment downloads) rather than inline-previewable content.
- Confirm whether an existing preview panel (e.g., `FilePreviewPanel`) already renders images/GIFs and can be reused.

## Analysis and decision rules (evidenced)
1. **Keep the existing `file` content block.** Do not add a new `video` message type; instead extend the file descriptor to recognize video MIME types and extensions. This preserves compatibility for history, bot artifacts, mobile uploads, and cross-channel messages with minimal change.
2. **Render native HTML5 `<video>`** inside the existing preview panel rather than building a separate player.
3. **First phase: MP4 only** (H.264/AAC). Defer transcoding, cover-frame extraction, duration reading, and WebM/MOV support to a second phase.
4. **Stabilize the media transport contract first:** add server-side tests for `Content-Disposition: inline` and HTTP Range request support before frontend work.
5. **Implementation order:** (1) server inline/Range tests; (2) frontend descriptor + video rendering + styles reusing the preview panel; (3) mobile upload entry, error prompts, and full test suite; (4) browser acceptance with small H.264/AAC MP4, no-audio MP4, oversized files, and unsupported-codec samples (verify play, pause, seek, fullscreen, orientation, error fallback).
6. **Deliver the result as a structured research report** (conclusion, current chain, recommended approach, implementation order, verification status) rather than claiming implemented changes.

## Verification guidance
- Run the relevant frontend test groups (e.g., `chat-message`, `messages-view`, `mobile-upload-view`) and report the actual counts.
- If the Go toolchain is unavailable locally, state that server tests must be re-run in CI or an environment with Go; do not claim they passed.
- Report only test results and repository state actually observed in the current run; re-verify current behavior at execution time instead of assuming the state described here persists.

## Boundaries
- This skill covers research and planning (a report-style deliverable), not the implementation of video preview itself. Do not claim code changes, merged behavior, or test outcomes that were not performed in the current task.
- Do not inherit or copy episode-specific details as reusable facts: `/tmp` artifact paths, internal session-log locations, or the originating repo's internal identifiers.
- Do not extend this evidence to arbitrary media players, non-chat products, or video formats beyond what the first-phase MP4 scope covers, unless current evidence supports the extension.
