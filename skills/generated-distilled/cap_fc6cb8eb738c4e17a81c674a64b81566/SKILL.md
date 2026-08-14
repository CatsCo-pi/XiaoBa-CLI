---
name: "standardize-table-export-xlsx"
description: "Advise on table/spreadsheet export changes with minimal main-repository impact: standardize newly generated tables to XLSX, convert legacy XLS via a separate conversion service, or keep XLS download-only with clear notice."
user-invocable: true
x-xiaoba-capability-handle: "cap_fc6cb8eb738c4e17a81c674a64b81566"
x-xiaoba-transition-id: "transition-6d8b0adc-e94e-43eb-ac33-eb500544b8f1"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-6:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#episode-episode:6:351c7176:settlement-2026-08-11T09:33:05.554Z"
---

# Standardize Table Export to XLSX with Minimal Main-Repository Changes

## When to use

Use when a user working on a main repository asks for alternative approaches to adding table/spreadsheet export or preview functionality, specifically out of concern that a large block of code would be added to the main repository.

Observed trigger (translated): "Are there other ways? I'm afraid you'll add a large chunk of junk code to the main repository."

## Decision rule

When the goal is to keep main-repository changes minimal while adding or changing table export:

1. **Prefer not modifying the preview component.** Have newly generated tables uniformly output XLSX.
2. **Handle legacy XLS separately.** Old XLS uploads are converted to XLSX by an independent conversion service, outside the main repository.
3. **Fallback when no conversion service is acceptable:** keep XLS download-only and clearly inform users that XLS is only downloadable (no preview/conversion).
4. **Recommendation:** standardize on XLSX output first — this yields the smallest main-repository footprint.

## Boundaries

- Reflects one completed exchange; applies only to export-format decisions where minimizing main-repository code changes is the stated goal.
- Covers the recommended strategy only. It does not cover implementing the conversion service, modifying the preview component, or any repository access, credentials, or write operations.
- Do not reuse while the user is correcting or iterating on the same task.
