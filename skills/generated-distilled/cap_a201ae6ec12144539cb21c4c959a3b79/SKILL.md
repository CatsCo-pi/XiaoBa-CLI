---
name: "record-pending-project-work"
description: "Records pending project work into a roadmap/planning document when the user asks to continue improving a project and note what remains to be done."
user-invocable: true
x-xiaoba-capability-handle: "cap_a201ae6ec12144539cb21c4c959a3b79"
x-xiaoba-transition-id: "transition-5b2848d9-220d-492b-a087-6bad73157b7f"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1288.jsonl#turn-2:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1288.jsonl#turn-2:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1288.jsonl#episode-episode:2:56c8b132:settlement-2026-08-06T08:59:20.617Z"
---

# Record Pending Project Work

## When to use
Use when the user asks to keep improving an ongoing project and to record the work that still needs to be done (for example: "那你先继续完善，把要做的东西可以先记录起来"), and the expected deliverable is a planning/roadmap document rather than code changes.

## Guidance
1. When the request is to "continue improving and record what needs to be done," produce a roadmap/planning document instead of jumping into implementation.
2. Structure the document so confirmed facts are separated from open items:
   - Product goals: the questions the project is meant to answer.
   - Confirmed baseline: existing implementation, modules, and interfaces — facts only, no speculation.
   - Unresolved questions that still require evidence.
   - Default choices for those open questions, explicitly labeled as assumptions pending evidence.
   - Current blockers and the ordered next steps.
3. Do not claim completed, deployed, or verified status that the evidence does not support. If access is blocked (for example, credentials failed or a channel is not yet authorized), record that as a blocker and do not start dependent work (such as endpoint probing) until a properly authorized channel exists.
4. Mark missing data as explicitly unknown instead of guessing.
5. Validate the document before delivery (e.g., secret scanning and structure checks), deliver it to the user (e.g., send the file to the chat), and summarize what was recorded plus the immediate next step.
6. Write the file inside the project's local tools directory and re-resolve paths after switching targets; do not carry over credentials, login states, or access from the source episode.

## Boundaries
- Applies only to a similar "record pending work" task; do not reuse this pattern while the user is correcting or iterating on the same task.
- Derived from one completed turn; it grants no access to servers, repositories, mailboxes, or accounts and inherits no permissions.
- Project-specific roadmap choices in the source episode (read-only first, manual restart confirmation, UTC storage, no raw dialogue in the dashboard, explicit unknown for missing data) were recorded assumptions for that project; apply them only where they fit the current project.
