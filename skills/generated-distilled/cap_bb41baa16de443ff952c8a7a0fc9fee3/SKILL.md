---
name: "retrieve-current-chat-page-icon"
description: "Retrieve the icon of the current conversation/chat page from the live chat interface instead of substituting the site favicon, and avoid labeling unverified assets as official."
user-invocable: true
x-xiaoba-capability-handle: "cap_bb41baa16de443ff952c8a7a0fc9fee3"
x-xiaoba-transition-id: "transition-06654c0f-fe7a-44b3-880c-da18a1aa882a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-24:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-24:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:25:d0e4cacc:settlement-2026-08-04T07:10:31.793Z"
---

# Retrieve Current Chat Page Icon

## When to use
Use when asked to provide, display, or verify the icon of the current conversation/chat page (e.g., the active chat interface on catsco.cc), as opposed to a site-level or cached icon.

## What to do
1. Fetch the icon from the **current chat interface itself** — the icon shown on the active conversation/dialog page.
2. Do not substitute the site favicon (e.g., the app.catsco.cc favicon) for the chat page icon; these are different assets and the favicon is not the chat page icon.
3. If you cannot obtain the icon from the current chat interface, say so explicitly rather than presenting an unverified asset as the official icon.

## Boundaries
- Applies only to retrieving the icon of the current conversation/chat page; do not generalize to arbitrary favicon or icon-retrieval tasks.
- Do not apply this pattern while the user is actively correcting or iterating on the same task — first re-check the current page state before answering.
- Do not label an icon as "official" unless it was actually retrieved from the current chat interface.
