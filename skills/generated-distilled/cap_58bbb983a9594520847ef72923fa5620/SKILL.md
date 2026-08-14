---
name: "extract-pdf-text-to-txt"
description: "Extract a PDF's text content into a plain-text TXT file and deliver it so the text can be read directly (e.g., when Claude Code cannot view the PDF)."
user-invocable: true
x-xiaoba-capability-handle: "cap_58bbb983a9594520847ef72923fa5620"
x-xiaoba-transition-id: "transition-36a9e1b3-e1ee-4958-92d1-ade3b48b19ed"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#turn-5:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#episode-episode:5:063b6ae1:settlement-2026-08-03T08:38:08.262Z"
---

# Extract PDF Text as a Readable TXT File

## When to use
Use when a user asks to "get the text out of a PDF" / "send the text in the PDF" because the PDF itself cannot be read directly in the current environment (for example, Claude Code cannot view the PDF's contents). Apply only when a new task matches this same user-facing capability; do not reuse this pattern while the user is correcting or iterating on the task.

## What to do
1. Locate the PDF the user is referring to. Only operate on a PDF that is already available to the current session; do not assume any access, credentials, or permissions beyond what is already present.
2. Extract the PDF's text content into a plain-text (`.txt`) file. The deliverable is a text file that can be read directly, not a formatted reproduction of the PDF layout.
3. Verify the extraction: check that the `.txt` file actually contains the expected text. The evidence does not specify the extraction method or whether extraction was complete, so do not claim a complete or faithful copy unless you have verified it. If extraction is partial or uncertain, state that explicitly.
4. Deliver the `.txt` file to the current chat so it can be read directly (e.g., via `send_file` with the file path and file name).

## Boundaries
- This covers extracting PDF text into a readable plain-text file and delivering it. It does not cover OCR of scanned images, layout/formatting preservation, other document formats (DOCX, HTML, etc.), or arbitrary file conversions.
- Do not inherit any file access, permissions, or credentials from the episode. Paths belong only to the current target; re-resolve common directories after switching targets (evidence cwd was `/opt/xiaoba-cli`, with the delivered file at `/tmp/html-link-skill-design/HTML页面官方入口注入Skill设计方案.txt`).
- Do not claim completeness of text extraction beyond what you actually verified.
