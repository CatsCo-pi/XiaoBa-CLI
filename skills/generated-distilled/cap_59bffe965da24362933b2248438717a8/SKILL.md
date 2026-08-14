---
name: "identify-website-footer"
description: "Identify and explain the terminology for a website's bottom bar (网站页脚 / Footer), including the typical contents of a full footer region."
user-invocable: true
x-xiaoba-capability-handle: "cap_59bffe965da24362933b2248438717a8"
x-xiaoba-transition-id: "transition-f2cd3d45-0ec8-441a-b99b-6224482a9601"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-9:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-9:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:9:477d4675:settlement-2026-08-04T05:56:07.314Z"
---

# Identify Website Footer (识别网站页脚)

## Purpose
Answer the user's question "这种底边栏叫什么" (what is this bottom bar called) for the bottom section of a web page, typically asked together with a screenshot of the page bottom.

## When to Apply
- User asks what a page's bottom bar / bottom section is called, with or without an attached screenshot.
- User asks to identify or name the bottom section of a website page.

Do not apply while the user is correcting or iterating on the same task, or for page sections other than the page-bottom footer region.

## Guidance
1. If the user message includes an attached screenshot, read it first via `read_file` using the full local cache path given in the user's message (the source episode used the full path `/opt/xiaoba-cli/data/attachments/catscompany/cc_group_grp_1261/20260804_105422_123_df65ed3c_image.png`). If the attachment content is not viewable, do not invent details about the image; ground the answer in the terminology below and the user's question.
2. The bottom bar of a web page is called **网站页脚**, English: **Footer**.
3. A complete footer region places the following at the page bottom: brand information (品牌信息), quick links (快捷链接), contact information (联系方式), QR code (二维码), and ICP filing information (备案信息).

## Boundaries
- The episode's recorded remark that "the current project uses a simplified black CTA footer" is an unverified remark from the assistant's answer; the attachment content was not observable in the evidence. Do not present it as reusable guidance or as a project default.
- This skill covers naming and explaining footer terminology and its typical contents; it is not a general web-design or layout-advice capability.
- The evidence is one completed Q&A turn; do not extend to other UI regions (navbar, sidebar, mid-page CTA) or to broader design guidance beyond footer composition.
