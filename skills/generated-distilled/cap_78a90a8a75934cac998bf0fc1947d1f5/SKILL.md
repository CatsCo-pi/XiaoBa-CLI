---
name: "diagnose-table-preview-failure"
description: "Diagnose why a table/spreadsheet preview does not work by checking file-format preview support: only CSV/XLSX preview is enabled and XLS is download-only with its preview button disabled."
user-invocable: true
x-xiaoba-capability-handle: "cap_78a90a8a75934cac998bf0fc1947d1f5"
x-xiaoba-transition-id: "transition-700f7460-5a8f-4daf-80ed-f619104ac21c"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#episode-episode:1:4ffe5c75:settlement-2026-08-11T09:23:42.020Z"
---

# Diagnose Table Preview Failure

## When to use
Use when a user reports that a table/spreadsheet preview does not work (e.g., "表格预览不了") and asks to investigate where the problem is. The bounded input is a codebase that has a spreadsheet preview/download feature.

## Guidance
1. Check which file formats the code opens for preview. In the observed codebase, only CSV and XLSX preview are enabled; XLS is explicitly configured as download-only, and its preview button is disabled.
2. If the failing file is XLS, the disabled preview is expected behavior by design, not a defect — explain that XLS is download-only.
3. If the failing file is XLSX (a format whose preview is enabled in this code), do not claim a definitive root cause from this episode. Request the file or the error message and continue diagnosing from there.
4. Do not assert that online parsing, subpackage, or build are normal — that statement was not corroborated by the evidence and must not be repeated as a verified fact.

## Boundaries
- The episode did not conclusively establish the root cause; the diagnosis was left open pending the user's file or error.
- Apply only when a new task matches this same user-facing capability; do not reuse the pattern while the user is correcting or iterating on the task.
- Do not generalize to other file types, generic preview systems, or unrelated spreadsheet features beyond the CSV/XLSX-preview, XLS-download-only design fact observed here.
