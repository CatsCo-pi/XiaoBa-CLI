---
name: "diagnose-spreadsheet-preview-failure"
description: "Diagnose why a spreadsheet attachment cannot be previewed by checking the file extension against the target system's actual format-support behavior — e.g., legacy .xls being handled as download-only while preview covers only .xlsx and .csv in the evidenced system."
user-invocable: true
x-xiaoba-capability-handle: "cap_5cee1af8ed3a42d6acb51ddc0cd32637"
x-xiaoba-transition-id: "transition-c19d5de9-29c4-4bed-8ae2-87bdcdae5e0d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#episode-episode:2:c447240c:settlement-2026-08-11T09:23:59.216Z"
---

# Diagnose Spreadsheet Preview Failure

## When to use
Use this when a user reports that a spreadsheet/table file cannot be previewed and asks where the problem is — for example, an uploaded attachment whose preview button is disabled (grayed out). The evidenced case is a `.xls` file with a gray preview button. Apply only to tasks matching this preview-failure scenario; do not reuse the pattern while the user is correcting or iterating on the same task.

## Diagnostic steps
1. Identify the exact file extension of the spreadsheet attachment (e.g., `.xls`, `.xlsx`, `.csv`) from the filename or attachment metadata before assuming the file is damaged.
2. Check which formats the current preview feature of the system in question actually supports. In the evidenced system, the observed behavior was that preview supports only `.xlsx` and `.csv` — treat this as a system-specific fact, not a universal default, and verify the target system's real format-support behavior rather than assuming it.
3. If the file is legacy `.xls`, the recorded diagnosis in this system was that `.xls` is handled as download-only, which disables the preview button — i.e., a format-support gap rather than file corruption. State this as the observed diagnosis for that system, not as a verified engineering fact about the code, and confirm against the target system's actual format-support configuration before asserting the cause.
4. Report the diagnosis clearly: the file is not broken; the preview simply does not cover `.xls`. Offer to add `.xls` preview support rather than claiming the file itself is defective.

## Boundaries
- This skill covers diagnosis only. The evidence records an offer to add `.xls` preview support; it does not document implementing that change, so do not present the fix as already completed and do not provide untested implementation details.
- Do not generalize the evidenced format-support behavior (`.xlsx`/`.csv` previewable, `.xls` download-only) to other systems or arbitrary file types; always verify the target system's actual behavior.
- Do not rely on attachment cache paths, file sizes, or byte offsets from the episode; identify files by extension and format-support checks only.
