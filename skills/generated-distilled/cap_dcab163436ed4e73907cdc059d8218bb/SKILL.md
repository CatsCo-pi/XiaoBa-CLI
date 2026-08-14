---
name: "legacy-xls-preview-advice"
description: "Advise on adding legacy .xls preview support to a frontend that already previews CSV/XLSX: keep existing previews, add a legacy XLS parser, add real XLS tests, keep files over 12MB download-only, with a temporary convert-to-XLSX workaround and a long-term original-format preview option."
user-invocable: true
x-xiaoba-capability-handle: "cap_dcab163436ed4e73907cdc059d8218bb"
x-xiaoba-transition-id: "transition-c683f174-59ee-4560-a41e-d719a5270d24"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#episode-episode:5:508cad1c:settlement-2026-08-11T09:31:58.621Z"
---

# Legacy XLS Preview Guidance

## When to use
Use when a user asks how to handle or solve preview support for legacy `.xls` files in a frontend that already previews CSV and XLSX, and where larger files are download-only rather than previewed.

## Recommended approach
1. Keep the existing CSV and XLSX preview behavior unchanged.
2. Introduce a parser that supports the legacy `.xls` format (old binary XLS, not only XLSX) into the frontend.
3. Add tests using real `.xls` files to validate the parser.
4. Preserve the existing size boundary: files over 12MB remain download-only and are not previewed.

## Temporary and long-term options
- Temporary workaround: convert the `.xls` file to `.xlsx` before previewing.
- Long-term solution: preview the original `.xls` format directly.

## Boundaries
- This skill captures one observed recommendation; do not overgeneralize to other file formats, arbitrary document previews, or non-frontend contexts without additional evidence.
- Do not apply while the user is correcting or iterating on the task.
- The episode records advice only; it does not evidence completed implementation, tests, or deployment, so do not claim those as done.
- No dependencies are evidenced for this capability.
