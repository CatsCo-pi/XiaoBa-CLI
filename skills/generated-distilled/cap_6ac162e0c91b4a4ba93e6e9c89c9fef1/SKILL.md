---
name: "review-dashboard-data-coverage"
description: "Read-only review of an existing monitoring dashboard codebase to identify data coverage gaps (fields actually collected vs. fields expected) and propose a minimal implementation plan, without modifying files or reading credentials."
user-invocable: true
x-xiaoba-capability-handle: "cap_6ac162e0c91b4a4ba93e6e9c89c9fef1"
x-xiaoba-transition-id: "transition-d7aba711-a6bc-4c5b-a224-02d341427299"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-5:validation:check_subagent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-5:delivery:write_file:call-id-8563e35a488f-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-5:delivery:write_file:call-id-24e494f46d5c-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#episode-episode:5:2a4508d8:settlement-2026-08-07T09:13:11.355Z"
---

# Review Monitoring Dashboard Data Coverage Gaps

## Purpose
Audit an existing monitoring dashboard codebase to determine which data fields it actually collects and displays versus which fields it is expected to cover, then propose a minimal implementation plan for the gaps. This is a read-only analysis: do not modify files and do not read credentials.

## When to apply
- The user asks to review/audit a monitoring dashboard (e.g., a cloud-instance or service dashboard) codebase for data coverage gaps and to propose a minimal implementation plan.
- The codebase contains a backend entry point (e.g., `app.py` with a remote collection script, runtime state, snapshot/API handlers) and a frontend `static/` directory (e.g., `index.html`, `app.js`, `styles.css`).

## Boundaries
- Read-only only: no file modifications, no test runs that alter state, no credential reads, no secret handling.
- Do not inherit prior session grants such as ak/sk persistence or root access from earlier conversations; any privileged or stateful action requires explicit current authorization in the present task.
- This skill produces the gap report and minimal implementation proposal; it does not implement the changes.
- Do not extend to arbitrary general code review without a dashboard data-coverage focus, and re-verify the current repository state at execution time (this guidance derives from a single episode).

## Inputs
- Path to the dashboard codebase directory.
- The expected target field set (e.g., Agent status, call volume, CPU time, RSS, providerState, reachability) as stated by the user or inferred from the dashboard's stated purpose.

## Procedure
1. **Enumerate the codebase** (`glob`) to map the file structure; note file count, the presence/absence of tests, and where backend vs. frontend code lives.
2. **Keyword scan** (`grep`) across `*.py`, `*.js`, `*.html`, `*.json` for the expected target fields (e.g., `agent|invoke|invocation|calls|requests|cpuTime|rss|memoryBytes|providerState|reachability`). Absence of matches corroborates a coverage gap.
3. **Trace the data path**: remote collection script (`REMOTE_SCRIPT`), per-instance collection, health classification, runtime state shape, public snapshot, dashboard API endpoints, and frontend render functions. Identify exactly which fields each stage consumes or emits.
4. **Compare collected vs. expected fields** and list each missing field explicitly, citing the file/function where it should be added.
5. **Write the gap report and minimal implementation plan** (which fields to add, where, and minimal wiring), keeping it bounded to what the review found.

## Decision rules
- If the remote collection script only reads instance-level metrics (e.g., `/proc/stat`, `/proc/meminfo`, `/sys/block`, `df`), instance load is covered but service/Agent-level fields (call volume, CPU time, RSS, providerState, reachability) are gaps.
- A hardcoded collection-method flag (e.g., `guest_fallback_active`) describes how data was gathered, not the cloud instance's real power state; flag it instead of treating it as actual status.
- `health` derived only from CPU/memory/filesystem thresholds does not cover service reachability or provider state; flag those as missing dimensions.
- A runtime state and snapshot schema that expose only instance fields (no business call counters, no Agent metrics) means the dashboard cannot satisfy service/Agent-level coverage.

## Deliverable expectations
- A gap report that separates "already covered" from "missing," with specific file/function evidence for each claim.
- A minimal implementation proposal (field-by-field, where to add collection, state, API, and rendering).
- Any dashboard output must exclude session bodies and credentials (aggregate at most, e.g., last-hour rollups), matching the reviewed design.
