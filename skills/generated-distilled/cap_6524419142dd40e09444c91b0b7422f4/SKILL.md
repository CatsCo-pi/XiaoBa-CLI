---
name: "diagnose-low-distillation-output"
description: "Diagnose why runtime distillation output is unexpectedly low when a user (e.g., speaker pi-dal) asks for reflection, by distinguishing scarce material from a blocked review/delivery pipeline, and deliver a retrospective diagnostic PDF report."
user-invocable: true
x-xiaoba-capability-handle: "cap_6524419142dd40e09444c91b0b7422f4"
x-xiaoba-transition-id: "transition-f97e4e2f-4f17-4a56-8090-0f7cf44d84ee"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#turn-2:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#episode-episode:2:3e8c5669:settlement-2026-08-03T03:42:07.470Z"
---

# Diagnose Low Distillation Output

## Purpose
Handle requests where a user (e.g., speaker pi-dal) reports that runtime distillation output is unexpectedly low and asks for a reflection/diagnosis, e.g., `怎么蒸馏这么少？反思一下` ("Why is distillation output so low? Reflect on it").

## Trigger
- The task is a new question about low distillation output that asks for reflection or diagnosis.
- Do not reuse this pattern while the user is still correcting or iterating on the same task.

## Steps
1. Do not treat a small number of distilled outputs as proof that material is scarce. Treat "genuinely little material" and "pipeline blockage" as competing hypotheses.
2. Check the current state of the distillation/review pipeline before concluding: how many items are reviewable versus still active, and how many quanta are awaiting retry. Re-derive these numbers at execution time; do not carry over counts from a prior report.
3. State the conclusion and the checks behind it in a retrospective diagnostic report.
4. Deliver the report to the requester (e.g., via send_file) using a descriptive file name such as `运行时蒸馏产出偏少-反思与诊断.pdf`.

## Boundaries
- This skill covers diagnosing the cause of low distillation output and delivering the retrospective report. It does not grant pipeline access, job control, or privileges beyond what the current session provides.
- Episode-specific counts (episodes, reviewable items, active jobs, quanta awaiting retry) were self-reported in one delivery and are not independently corroborated; do not present them as established facts or reusable constants.
- File paths observed in one environment (e.g., cwd `/opt/xiaoba-cli`) are scoped to that delivery target; re-resolve common directories after switching targets and do not assume path portability.
- Evidence comes from a single completed turn; keep conclusions bounded to what the current pipeline state actually shows at execution time.
