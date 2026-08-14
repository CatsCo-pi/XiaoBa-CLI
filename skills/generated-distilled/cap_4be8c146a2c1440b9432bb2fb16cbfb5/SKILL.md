---
name: "kpop-gen4-gen5-representative-songs"
description: "Produce a Chinese-language PDF quick-reference of representative songs for K-pop fourth- and fifth-generation boy and girl groups, compiled by broad reach, chart performance, and recognizability with generation-boundary caveats, and deliver the PDF to the current chat."
user-invocable: true
x-xiaoba-capability-handle: "cap_4be8c146a2c1440b9432bb2fb16cbfb5"
x-xiaoba-transition-id: "transition-564e5627-8e61-4ef3-a385-8f6e0247c835"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#turn-6:delivery:write_file:call-id-c8716118d273-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#turn-6:delivery:write_file:call-id-4dfce4f024b8-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#turn-6:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#episode-episode:6:df0e33b9:settlement-2026-07-27T10:45:48.062Z"
---

# K-pop 四代团五代团代表作速查（PDF 快查表）

## When to use
Apply when a user asks in Chinese for the representative songs/works of K-pop fourth- and fifth-generation groups (e.g., "四代团五代团代表作"). Keep the skill bounded to this generation scope and quick-reference format; do not extend it to other music genres, other generations, or general report-writing tasks. Do not reuse the pattern while the user is correcting or iterating on the same request.

## What to produce
A Chinese-language PDF quick-reference (速查表) organized into:
- 四代女团 and 四代男团
- 五代女团 and 五代男团
- 快速抓重点 (quick picks: a few most representative songs per generation/gender)
- 口径说明 (methodology and classification caveats)

## Generation convention
- Fourth generation ≈ groups debuting 2018–2022; fifth generation ≈ groups debuting from 2023 onward.
- State that K-pop has no unified official generation standard: media and fan communities may classify groups debuting around 2018 or during 2022–2023 differently. In the observed delivery, THE BOYZ was noted as often treated as a fourth-generation precursor, and tripleS and KISS OF LIFE as classifiable as either late fourth generation or fifth generation.

## Song selection rule
Select representative songs by combining broad public reach, chart performance, and group recognizability. There is no official "representative song" title, and the selection may change as newer songs achieve different results. Present the lists as a working convention, not an official ranking, and do not invent citations, chart metrics, or popularity data not available at execution time.

## Delivery workflow (as observed)
1. Create a JSON content file (`content.json`) with `delivery_type: "report"`, A4 portrait page, a `meta` title/subtitle, and `export.pdf: true`, containing the sections above as `heading`, `list`, and `paragraph` items.
2. Create an authoring request file (`request.json`) with `mode: "author"`, intent "Create a Chinese PDF quick reference of K-pop fourth and fifth generation groups and representative songs.", the input path to the content file, and options `name`, `template: "briefing-note"`, `output_dir`.
3. Send the rendered PDF to the current chat with a descriptive file name (e.g., `K-pop四代五代团代表作速查.pdf`).

## Boundaries and cautions
- Do not hard-code the absolute paths from the observed episode (e.g., `/opt/xiaoba-cli/...`). Paths are scoped to the delivery target; resolve a working directory in the current target context and re-resolve after switching targets.
- File write and delivery require the current target context (filesystem write and file delivery to the active chat); do not assume access or permissions beyond what the current session provides.
- The observed delivery was not independently fact-checked; keep the "no unified official standard" and "representative song is not an official title" caveats in the output so the content is presented as a compilation, not an authoritative ranking.
