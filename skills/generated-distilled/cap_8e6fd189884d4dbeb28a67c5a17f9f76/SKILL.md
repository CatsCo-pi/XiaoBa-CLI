---
name: "create-professional-solution-demo-presentation"
description: "Create a concrete, professional solution-demonstration presentation document (PDF) with professional visuals for a named solution, sourcing or generating missing images, and notify the user only after delivery completes."
user-invocable: true
x-xiaoba-capability-handle: "cap_8e6fd189884d4dbeb28a67c5a17f9f76"
x-xiaoba-transition-id: "transition-3d90bc2f-5a14-4924-a19e-9c16e4000970"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#turn-1:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1160.jsonl#episode-episode:1:e48deb3d:settlement-2026-07-30T15:28:51.854Z"
---

# Create a Professional Solution-Demo Presentation

## When to use

Use this capability when the user asks for a concrete, professional solution-demonstration / explanation document (a "方案演示说明") for a specific solution, explicitly requiring professional presentation and professional visuals, and indicates that any missing visual elements may be obtained by searching for images or generating images. A typical marker is the user asking to be told only after the work is finished ("你弄完再跟我说").

Do **not** use this for arbitrary report writing, unrelated document types, or while the user is actively correcting or iterating on the same task.

## Guidance

1. Produce a professional presentation-style PDF for the named solution (e.g., a file name in the pattern `<solution>方案演示.pdf`), structured as a concrete demonstration/explanation of the proposed solution.
2. Keep the presentation professional in both content and visuals. When a needed visual element is missing, search for a suitable image or generate one rather than leaving a placeholder.
3. Work on the active target and re-resolve working directories for that target. Do not assume any recorded absolute file path or target from prior runs still exists.
4. Deliver the finished PDF to the user (e.g., via a file-send operation) and confirm the send completed (for example, "File sent to current chat") before notifying the user. Notify only after completion; do not send interim progress updates.

## Boundaries

- Apply only when the request matches this user-facing capability: a concrete, professional solution-demonstration presentation with professional visuals. Do not extend the pattern to arbitrary articles, reports, transcripts, or general document generation.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
- Do not inherit access, paths, or permissions from the recorded episode. The observed delivery targeted a developer local computer (`agent_self`), and its paths are scoped to that target; common directories must be re-resolved after switching targets.
- The delivered artifact's page-level contents and quality (e.g., a claimed 11-page structure covering architecture, model system, workflow, case, implementation plan, and acceptance metrics) were not independently verified in the recorded evidence. Settlement reflects completed delivery without contradiction, not explicit user acceptance. Do not assert specific page counts or section lists as verified requirements.
