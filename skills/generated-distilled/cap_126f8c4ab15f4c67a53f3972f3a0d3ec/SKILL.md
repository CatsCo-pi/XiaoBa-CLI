---
name: "deliver-current-skills-list"
description: "Deliver the currently available Skills list (a dated PDF) to the current chat, using the live Current Skill Registry at execution time with the observation time instead of episode-recorded counts."
user-invocable: true
x-xiaoba-capability-handle: "cap_126f8c4ab15f4c67a53f3972f3a0d3ec"
x-xiaoba-transition-id: "transition-6404f55f-43f7-480e-a176-414c5baa8ef8"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1124.jsonl#turn-1:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1124.jsonl#episode-episode:4:bb8aad17:settlement-2026-07-30T06:00:03.836Z"
---

# Deliver Current Skills List

## When to use
Use when the user asks for the currently available Skills list (e.g., `当前可用Skills清单`) or says "continue" to complete delivery of that list to the current chat.

## What to do
1. Confirm the current available Skills list document to deliver. In the recorded episode, a PDF named `当前可用Skills清单-20260730.pdf` was delivered to the current chat.
2. For any inventory content presented (counts, skill names, active/enabled state), derive it at execution time from the single authoritative Current Skill Registry: verify the discovered Skill directories and their state, and include the observation time. Never hard-code counts or names from this episode; the recorded "41 items / 36 auto-settled + 5 locally installed" figures are episode-recorded claims, not reusable constants.
3. Deliver the document to the current chat using the file-delivery tool, passing the file path and the display file name.
4. Re-resolve paths on the current target. The path from this episode (`/opt/xiaoba-cli/work/pdf-author-editor-runs/current-skills-20260730-v2/Skills--20260730.pdf`) belongs only to the original target and must be re-resolved after any target switch.

## Boundaries
- Apply only when the new task matches this capability (requesting the current available Skills list, or finishing that delivery). Do not reuse this pattern while the user is correcting or iterating on the task.
- Do not claim PDF QA or verification outcomes beyond what was actually executed in the current run; the settlement record is recorded metadata, not independent proof of QA or item counts.
- This skill is derived from a single completed turn and does not generalize to arbitrary file-sending or report-writing tasks.
