---
name: "create-brand-footer-preview"
description: "Produce a minimal preview version of a brand's page footer (trademark, brand name, short phrase, call-to-action button) with the trademark sourced by the assistant, and deliver it as a PNG."
user-invocable: true
x-xiaoba-capability-handle: "cap_313cb932924f420fbdbe0049bfe7f052"
x-xiaoba-transition-id: "transition-d8ac0326-fda3-4ddb-aff6-51b2c34d7133"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-11:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:11:0007bd26:settlement-2026-08-04T06:08:17.246Z"
---

# Create a Brand Footer Preview

## When to use
Use when the user asks you to make a preview version of a brand page's footer and instructs you to obtain the trademark/logo yourself (e.g., "你做一版我看看，商标你自己爬下来吧" — "make a version so I can see it, crawl the trademark yourself"). This is a narrow design-iteration capability; do not reuse it while the user is still correcting or iterating on the same task.

## What to do
1. Produce a preview image of the page footer, keeping it minimal: the brand's trademark, the brand name, a short phrase, and one primary call-to-action button.
2. When the user asks you to source the trademark yourself, obtain it from the brand's official website (for example, its recognizable logo mark). Only state that a trademark was fetched or crawled if an actual retrieval tool call occurred in the current session; do not assert a crawl that is not backed by tool evidence.
3. Deliver the preview as a PNG via send_file with a descriptive file name (e.g., `<brand>-footer-preview.png`).

## Boundaries
- Applies only to producing a preview version of a brand footer whose trademark is sourced by the assistant. Do not extend this to full website crawling, trademark rights research, or general-purpose image generation.
- File paths belong to the target they were resolved on (in the source episode, the developer's local computer with cwd `/opt/xiaoba-cli`). Re-resolve common directories after switching targets; do not inherit path access from past sessions.
- The source episode records a completed delivery settled without contradiction; it does not evidence user validation of the artifact, so adjust if the user later requests changes.
