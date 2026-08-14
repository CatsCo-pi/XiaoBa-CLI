---
name: "inline-video-embedding"
description: "Embed videos inline in messages like photos and GIFs using a native HTML video player with playback, progress, and volume controls, falling back to a downloadable file when inline playback is unsupported."
user-invocable: true
x-xiaoba-capability-handle: "cap_21836b88ee664ac8bcd980eb3911f2be"
x-xiaoba-transition-id: "transition-16b4cc68-2a33-47e9-9e7b-e19e71475001"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-13:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-13:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:13:aca4b488:settlement-2026-07-27T11:19:29.147Z"
---

# Inline Video Embedding (message preview)

## When to use
Apply when a user asks why a video needs a separate "preview" instead of being embedded like photos and GIFs, or otherwise requests that a video be shown directly inside a message rather than as a file that opens a new page.

## Trigger
User intent along the lines of: "为什么需要预览？而不是像照片和gif那样嵌入？" (Why is a preview needed instead of embedding like photos and GIFs?)

## Guidance
- Interpret "video preview" as **direct in-message embedding** — the video appears inside the message like a photo or GIF, not as a file attachment that the user must open in a new page.
- Implementation approach: use a web-native HTML `video` element as an inline player with playback, progress, and volume controls.
- Fallback: when inline playback is not supported, fall back to offering the video as a downloadable file.

## Boundaries
- This is a proposed implementation preference from a single completed interaction; it does not constitute verified runtime, browser-compatibility, or deployment evidence. Do not claim that inline playback works in any specific environment.
- Do not reuse this pattern while the user is actively correcting or iterating on the task.
- Do not extend this guidance to arbitrary media handling, uploads, streaming, or non-message contexts not covered by the evidence.
