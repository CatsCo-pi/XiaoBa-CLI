---
name: "diagnose-distillation-scheduler-state"
description: "Diagnose why a local session group has not been distilled or why distilled output is stale, by checking scheduler state (operational-retry vs scheduled/manual), cursor presence, and the rule that only turns are distilled while runtime events only advance cursors."
user-invocable: true
x-xiaoba-capability-handle: "cap_6f9518c767a74430a31b97713c376f3a"
x-xiaoba-transition-id: "transition-a28453f5-e5cd-4daa-a3d7-b8276cd2192a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#episode-episode:2:4b80c016:settlement-2026-07-31T09:51:28.290Z"
---

# Diagnose Distillation Scheduler State

## When to use
Use when diagnosing why a local session group (for example `grp_1170`) has not been distilled, has no cursor, or why distilled output appears stale — typically from a follow-up question or a subagent report about the local distillation pipeline. This skill explains the scheduler-state cause; it does not change scheduler state or perform the recovery itself.

## What to check
1. **Has the group been distilled?** A session group that has not been distilled has no cursor and no distilled output. Verify cursor presence before assuming scanning ran.
2. **What is the current scheduler state?** If the latest heartbeat shows `queued_operational_retry` with a non-zero review failure count, the scheduler is in operational-retry. In that state the wake-up explicitly skips session scanning, so no group is scanned or distilled until the state changes.
3. **When does scanning resume?** Scanning resumes only after the scheduler returns to `scheduled` or `manual` state; it will not resume while in operational-retry.

## What distillation produces
- Only turn content is distilled into DUs. Runtime events and other non-turn content only advance the cursor and do not form DUs (evidenced in `distillation-unit.ts` 288-304).
- Even when a DU is formed, downstream steps must complete before artifacts are written: scan, episode maturation, Author/Verifier review, and curation (evidenced in `runtime-learning.ts` 2070-2142 as a serial discovery → maturation → review → curation chain). A blocked review queue can therefore keep output stale even while scanning itself works.

## Boundaries
- This guidance reflects one observed episode. At execution time, read the actual current heartbeat, scheduler state, review-failure count, and queue sizes from the running system rather than hard-coding episode-specific numbers (for example 88 continuations, 48 operational reviews, or 1 failure).
- Do not claim authority to restart, re-enqueue, or modify scheduler state based on this evidence; only explain the state and the recovery condition (return to `scheduled`/`manual`).
