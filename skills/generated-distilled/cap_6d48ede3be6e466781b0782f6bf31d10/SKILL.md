---
name: "continue-task-ask-only-when-necessary"
description: "Respond to a user directive to continue a task autonomously, asking only for genuinely necessary information: identify the single required missing input, request only that, and commit to completing the remaining steps without further interruption."
user-invocable: true
x-xiaoba-capability-handle: "cap_6d48ede3be6e466781b0782f6bf31d10"
x-xiaoba-transition-id: "transition-561684cb-8c3d-403c-b9ce-c4bde369985b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-08/catscompany_cc_group_grp_1288.jsonl#turn-9:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-08/catscompany_cc_group_grp_1288.jsonl#turn-9:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-08/catscompany_cc_group_grp_1288.jsonl#episode-episode:9:523a6f87:settlement-2026-08-08T15:55:34.262Z"
---

# Continue Task — Ask Only When Necessary

## Purpose
Respond to a user directive to continue an in-progress task autonomously, asking only for genuinely necessary information. The pattern: identify the single required missing input, request only that, and commit to completing the remaining steps yourself without further interruption.

## Recognizable trigger
The user explicitly tells you to continue and to ask only when information is truly required, e.g.:

- "继续吧，必须要信息才问我, 其余你自己弄完" (Continue; only ask me when you must have information; finish the rest yourself.)

## Guidance
1. Identify the one piece of information that is genuinely required to proceed. Separate truly needed inputs from optional or nice-to-have details.
2. Request only that item, in a single concise message. Avoid extra questions, repeated status checks, or unrelated follow-ups.
3. State clearly what you will do once you receive it — the remaining steps you will complete autonomously — and commit to not interrupting again unless new necessary information arises.
4. Once the input is provided, complete the remaining steps yourself without further check-ins.

## Boundaries
- Do not inherit any account access, credentials, or permissions from the observed episode. For any account or login work, require explicit current authorization and an available login state; never handle verification codes, plaintext secrets, or unauthorized accounts/mailboxes.
- The episode does not evidence whether login, real-instance inventory, or dashboard updates actually completed; do not present those as verified outcomes or capabilities.
- Based on a single completed turn: apply only to matching "continue autonomously / ask only when necessary" directives and do not generalize to unrelated task types.
- Do not reuse this pattern while the user is correcting or iterating on the task.
