---
name: "spreadsheet-preview-test"
description: "Create a small standard XLSX workbook and deliver it to the current chat so the user can verify whether the dialog can preview the file."
user-invocable: true
x-xiaoba-capability-handle: "cap_c18c3fe881964f5cb5b11ce48c9e8df1"
x-xiaoba-transition-id: "transition-1343a41b-8d06-4b33-b0e9-4be4ffbf040f"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-3:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#episode-episode:3:b38c514e:settlement-2026-08-11T09:25:29.787Z"
---

# Spreadsheet Preview Test (发送表格用于预览测试)

## When to use
Use when a user asks you to **create a simple spreadsheet/table (XLSX) and deliver it to the current chat** so they can check whether the dialog can preview/display it (e.g., "做一个表格发给我 看看这个对话框能不能预览").

Do **not** use for generating reports, arbitrary document writing, or any table task where preview testing in the current dialog is not the goal.

## Guidance

1. **Confirm the task is a preview test**: the user wants a spreadsheet delivered to the current chat to verify whether the dialog preview works. Match this bounded intent before proceeding.
2. **Produce a small, standard XLSX workbook**: create a minimal valid `.xlsx` file with a descriptive worksheet name (e.g., "预览测试"). Keep it simple — the goal is previewability, not rich content.
3. **Deliver the file to the current chat** using `send_file` with:
   - `file_path`: the absolute path of the generated workbook in the current environment's working directory;
   - `file_name`: a clear, user-friendly display name (e.g., `表格预览测试.xlsx`).
   - Do not hard-code episode-specific paths (e.g., `/tmp/catsco-dialog-preview-test.xlsx`, `/tmp/catsco-xlsx-generator.Ku5SEQ`). Re-resolve paths in the current environment; paths from prior targets must be re-resolved after switching targets.
4. **Report the delivery and request verification**: tell the user the file name and sheet name, and ask them to use the dialog's preview function to confirm whether it displays correctly.

## Boundaries and limitations
- This skill is derived from a single completed turn and may not generalize; apply only to tasks matching the capability above.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
- Do **not claim** the preview displayed successfully. The evidence shows the file was delivered and the user was asked to preview it, but no user confirmation that the preview rendered was recorded.
- Only use file paths and write access available in the current environment for the current target; do not inherit access or permissions from the episode.

## Evidence
- User intent: "[发言人: ddl] 要不然你现在做一个表格发给我 看看这个对话框能不能预览"
- Completed action: `send_file` delivering `/tmp/catsco-dialog-preview-test.xlsx` as `表格预览测试.xlsx` (sheet "预览测试") to the current chat.
- Settlement: delivery attempt completed without contradiction; preview success remains unconfirmed.
