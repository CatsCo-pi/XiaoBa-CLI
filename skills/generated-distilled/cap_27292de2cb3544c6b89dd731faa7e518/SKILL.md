---
name: "improve-ctyun-monitor-dashboard"
description: "Complete or improve the Tianyi Cloud (天翼云) monitoring dashboard adapter in the workspace: prefer the official monitoring API for CPU, memory, load, file system, and I/O metrics with host-collection fallback, update app.py, static/app.js, and tests in tandem, and verify before reporting completion — without handling AK/SK credentials or deploying publicly without current authorization."
user-invocable: true
x-xiaoba-capability-handle: "cap_27292de2cb3544c6b89dd731faa7e518"
x-xiaoba-transition-id: "transition-eabe3596-7e3e-48fe-8500-a338b183d410"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1085.jsonl#turn-2:validation:check_subagent:call-id-b39b710ad94a-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1085.jsonl#turn-2:validation:check_subagent:call-id-eacb9ac36295-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1085.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1085.jsonl#episode-episode:2:fa47e2f5:settlement-2026-08-03T03:18:33.831Z"
---

# Improve Tianyi Cloud Monitoring Dashboard Adapter

## When to apply
Use when a user asks to complete, improve, or refine the Tianyi Cloud (天翼云) monitoring dashboard in the workspace — the `tools/ctyun-monitor-dashboard` directory — for example "你来完善看版吧" ("go ahead and improve the dashboard"). Trigger words include completing or improving the dashboard (看板) or its monitoring API adapter.

Do not apply while the user is correcting or iterating on the same task, or to dashboards for other clouds, generic dashboards, or unrelated monitoring stacks.

## What to do
1. Work locally within `tools/ctyun-monitor-dashboard`. Inspect the existing adapter and dashboard code first (e.g., `skills/manage-ctyun-cloud/scripts/ctyun_openapi.py`, `tools/ctyun-monitor-dashboard/app.py`, `static/app.js`, `tests/test_app.py`) before editing.
2. Prefer the official Tianyi Cloud monitoring API for CPU, memory, load, file system, and I/O metrics, and keep the existing host-collection path as a fallback.
3. Update backend (`app.py`), frontend (`static/app.js`), and tests (`tests/test_app.py`) together. Prefer targeted `edit_file` edits over brittle inline python string-replace shell commands; if a shell edit fails, recover with a clean file edit and re-read the file to confirm the change applied (e.g., verify the line-count delta) before moving on.
4. Verify before reporting completion: run the test suite and a real metric collection against the target region, and only state results (e.g., "tests passed") that you directly observed. If verification is still in progress or unconfirmed, say so instead of claiming success.

## Boundaries and guardrails
- Do not copy, request, or log AK/SK or any cloud credentials.
- Do not deploy to the public network unless current authorization and login state are confirmed; if remote login is refused, leave the public version untouched and running.
- This guidance derives from a single completed episode for this specific dashboard; it does not generalize to other clouds, dashboards, or monitoring stacks. Completion and test results were reported by the assistant but independent verification was limited, so treat such claims as unverified unless directly observed.
