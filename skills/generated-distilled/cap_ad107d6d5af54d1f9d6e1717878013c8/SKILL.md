---
name: "report-background-task-completion"
description: "Decide whether delayed background-task results warrant a concise user-facing update, and report only meaningful, supported outcomes without replaying internal process."
user-invocable: true
x-xiaoba-capability-handle: "cap_ad107d6d5af54d1f9d6e1717878013c8"
x-xiaoba-transition-id: "transition-7c86efb5-d399-4ee8-b0d1-24013aba9a6d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#episode-episode:7:618d521c:settlement-2026-07-28T05:04:59.558Z"
---

# Report Background Task Completion

Use this guidance when background subtask results arrive after the main user-facing response and the user did not explicitly wait for them.

## Decide Whether to Reply

- Identify whether the returned results complete or materially advance an item the user cares about.
- Send a brief supplement only when the results add user-facing value.
- Do not reply when the results add no meaningful information.
- Do not enumerate internal subagent activity or restate the full execution process.

## Compose the Supplement

- State the newly completed outcome directly and concisely.
- Distinguish reported completion from verified completion. When the available evidence is only a compressed subtask summary, describe it as a reported result unless the underlying artifacts have been checked.
- Mention the current work state or next step only when it is supported by the available result and useful to the user.

## Boundaries

- Apply this only to delayed background-task result delivery, not while the user is correcting or iterating on the task.
- Do not infer implementation quality, test status, commit status, or PR readiness from a completion label alone.
- When more detail or stronger confirmation is needed, inspect the available subtask state and relevant workspace artifacts before making specific claims.
