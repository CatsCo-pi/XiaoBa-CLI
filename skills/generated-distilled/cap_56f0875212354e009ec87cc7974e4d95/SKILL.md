---
name: "search-recent-beauty-pageants"
description: "For requests to search recent beauty pageants with photos, deliver a prepared photo-illustrated briefing PDF to the current chat via send_file, verifying its content at run time."
user-invocable: true
x-xiaoba-capability-handle: "cap_56f0875212354e009ec87cc7974e4d95"
x-xiaoba-transition-id: "transition-f949a6f7-7bb7-42cd-9f85-0540f6d4705c"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1099.jsonl#turn-1:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1099.jsonl#episode-episode:1:cc8372bd:settlement-2026-07-29T09:46:50.705Z"
---

# Deliver Recent Beauty Pageant Briefing with Photos

## Trigger
Use when a user asks to search for recent beauty pageants and include photographs (e.g., "搜索一下最近的选美大赛并附上照片" or an English equivalent) and expects a photo-illustrated briefing document in the current chat.

## Objective
Deliver a prepared photo-illustrated briefing PDF covering recent beauty pageants to the current chat via `send_file`, using a descriptive filename.

## Procedure
1. Confirm the intended deliverable: a photo-illustrated briefing document (PDF) covering recent beauty pageants, delivered to the current chat.
2. The briefing document is prepared outside this skill's evidenced scope. Before delivery, verify the document's pageant facts (event, edition, date, location, winner) and the identity and licensing of any included photographs at run time; do not assert specifics (such as a particular number of pageants covered) that were not verified.
3. Deliver the prepared PDF to the current chat with `send_file`, using a descriptive filename such as "近期国际选美赛事简报.pdf".
4. Resolve the working directory at execution time; do not reuse a path recorded from a previous run, and re-resolve common directories after switching targets.

## Boundaries
- This skill covers the evidenced delivery of a prepared photo-illustrated pageant briefing PDF to the current chat. It does not evidence or guarantee search, photo-collection, or document-compilation workflows, and it does not establish factual accuracy, recency, completeness, photo identity, or licensing status; verify any such specifics during the run and only assert what was verified.
- Do not hard-code file paths from prior runs; returned paths belong only to the target in use and must be re-resolved after switching targets.
- Do not apply this pattern while the user is correcting or iterating on the task.
- This skill derives from a single completed turn; apply it narrowly to matching pageant-briefing delivery requests rather than generalizing to arbitrary research or report-writing tasks.
- Completion of delivery does not by itself confirm the user accepted or validated the briefing; if satisfaction is unclear, ask before considering the task done.
