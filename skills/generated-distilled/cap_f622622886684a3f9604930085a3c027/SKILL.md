---
name: "report-work-item-status"
description: "Answer progress-status inquiries (e.g., '到哪一步了' / 'where are we at') by stating the current phase, reporting completed items with concrete evidence, and explicitly listing remaining open items without prematurely claiming delivery."
user-invocable: true
x-xiaoba-capability-handle: "cap_f622622886684a3f9604930085a3c027"
x-xiaoba-transition-id: "transition-8c69b5fb-6872-4754-979c-00361aa90e13"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1150.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1150.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1150.jsonl#episode-episode:2:d08d7f80:settlement-2026-07-31T01:23:02.526Z"
---

# Report Work Item Status

## When to use

Use when the user asks where a currently tracked work item stands — a progress-status inquiry such as "到哪一步了" / "where are we at" / "which step is it at now". Do not use this while the user is correcting or iterating on the same task.

## Guidance

When answering a progress-status inquiry:

1. **Name the current phase explicitly.** State which phase the work is in (e.g., the closing/finalization phase of the item) rather than implying it is finished.
2. **Report completed items with concrete evidence.** Cite what was actually accomplished: integrations that were connected, test counts that passed (e.g., 18 specialized tests), evidence artifacts that were generated (e.g., real HTTP/AI evidence), and the latest commit reference. Distinguish completed work from work that merely started.
3. **Note the current workspace state** if known, such as uncommitted changes still present.
4. **Explicitly list what is not yet done before delivery can be claimed.** In this episode the open items included: concurrency/idempotency handling, TTL handling, complete routing identity, the full test suite, latest compilation/build, page screenshots/video capture, the PDF report, and independent review. Re-derive the actual open items from the current context each time rather than reusing this list as a default.
5. **Do not claim delivery or completion** while any verification or remaining items are still open.

## Boundaries

- This capability comes from a single status-inquiry turn about one work item (缓存观测 V1). The specific completed/remaining item lists are episode facts, not reusable defaults; always re-derive status from the current context.
- Do not apply while the user is correcting or iterating on the same task.
- Do not reproduce personal identifiers (speaker names, user IDs) in responses.
- Answer only from information available in the current context; this skill grants no repository, credential, or external access.
