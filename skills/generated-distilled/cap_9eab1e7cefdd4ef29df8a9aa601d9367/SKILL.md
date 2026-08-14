---
name: "catsco-footer-appearance-spec"
description: "Write a bounded Markdown specification document for the CatsCo artifact footer's appearance and responsive rules (design goals, fixed content, visual rules, desktop/compact dimensions, acceptance criteria, counter-examples) and deliver it, without modifying any existing skill."
user-invocable: true
x-xiaoba-capability-handle: "cap_9eab1e7cefdd4ef29df8a9aa601d9367"
x-xiaoba-transition-id: "transition-f89a03a9-1734-4661-95a0-e4a2a02281fa"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-22:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-22:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:23:bae667e9:settlement-2026-08-04T07:04:13.002Z"
---

# CatsCo Footer Appearance Specification

## When to use
Use this when the user asks to consolidate the CatsCo artifact footer appearance work into a written document and explicitly instructs that the existing skill must not be modified (e.g., "你不许改skill，你写一个文档出来" — "don't change the skill, write a document"). The task is a documentation deliverable; it is not a change to the skill, the publisher, or the live page.

## Core constraints
- Do not modify any existing skill, the publishing flow, link semantics, QA flow, or upstream page content.
- The document constrains only the CatsCo automatic footer's appearance and responsive presentation.
- Mark the document as pending manual integration into the cloud-html-artifact skill (in the episode: "待人工并入 cloud-html-artifact skill").

## Deliverable
Write a Markdown specification file (e.g., `/tmp/CatsCo-Artifact-页脚外观规范.md`) and send it to the user. Structure the document with these sections:

1. **Status and scope** — appearance-only constraint statement; no changes to publishing, links, QA, or upstream content.
2. **Design goals** — the footer is a clean, credible, clickable CatsCo brand entry for visitors arriving from mini-games and small sites; it should read like a complete, restrained traditional website footer, not an ad banner, a block of links, or a big card.
3. **Fixed content** — left brand area (official gold logo, CatsCo wordmark, tagline "喜欢这个作品？你也可以做一个。"); right action area with a single CTA button "用 CatsCo 做一个 ↗" as the only CTA; the rest of the footer must not act as a whole-link block. Exclude QR codes, social accounts, contact info, complex navigation, filing info, and secondary CTAs.
4. **Base visual rules** — deep black background (suggested #090A0C); gold accent (suggested #D4A853) for the official logo and primary button; white body text with a low-contrast light gray tagline; clean, flat, whitespace-rich style with at most a slight gold shadow on the button; no exaggerated gradients, glassmorphism, or large animations; clear spacing between the footer and the content above it.
5. **Desktop default dimensions** — evidenced values: top margin 48px; padding roughly 42px top/bottom and at least 22px left/right; logo 48×48px; CatsCo wordmark 26px bold; tagline 14px. Carry over the remaining numeric details from the session's delivered document when reproducing it.
6. **Responsive/compact rules** — CTA keeps content width (about 140–155px) and is never full width; compact sizes such as 16px horizontal padding, 30px logo, 20px wordmark, 12px tagline, 12px CTA font; the footer may grow slightly taller when the brand tagline wraps, but stays visually compact.
7. **Current copy and links** — tagline "喜欢这个作品？你也可以做一个。"; button "用 CatsCo 做一个 ↗"; official site https://app.catsco.cc/
8. **Visual acceptance criteria** — check at least four views: desktop, 800px, 630px CatsCo sidebar, and 390px/320px narrow views. Every view must show exactly one CatsCo footer; brand on the left and CTA on the right; the CTA's top and bottom within the brand area's vertical range (not below it); the CTA not full width and clearly clickable; no horizontal scrollbar, obscured content, or truncated logo/button; no old footer, old CTA, or duplicate brand entry.
9. **Counter-examples** — stacking the footer on narrow screens; pulling the button into a full row on narrow screens; the footer being forced into a column by upstream @media rules; passing only local or non-sidebar-width screenshots without verifying the real 630px sidebar; pages that keep both an old footer and the auto-injected footer.
10. **Integration principles** — when later merged into a skill, use this document only as the CatsCo Standard Footer appearance source; functionality, publishing, link safety, QA, and version strategy continue to follow existing rules and must not change because of this appearance spec.

## Delivery
- Use `write_file` with a descriptive filename under /tmp, then `send_file` to deliver the document to the current chat.
- In the reply, state plainly that no skill, publisher, or page was changed this round.

## Boundaries
- Apply only when a new task matches the same user-facing capability evidenced here: producing the CatsCo footer appearance specification document under the instruction not to modify the skill.
- Do not reuse this pattern while the user is correcting or iterating on the task.
- Do not generalize to arbitrary documentation requests, publishing workflows, or pages outside the CatsCo artifact footer.
