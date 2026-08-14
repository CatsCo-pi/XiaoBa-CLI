---
name: "acknowledge-session-route-probe"
description: "Acknowledge a dedicated session-route probe with confirmation that no commands are executed, repositories inspected, or files modified."
user-invocable: true
x-xiaoba-capability-handle: "cap_b6244ec647d4444682ce72abf4b1e15e"
x-xiaoba-transition-id: "transition-86047ec7-2e45-4e66-a4aa-030fa1fece07"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1368.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1368.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1368.jsonl#episode-episode:1:4f780959:settlement-2026-08-07T01:53:36.564Z"
---

# Acknowledge Session-Route Probe

## When to use
Use when a user sends a loop transport probe that requests acknowledgment of a dedicated session route and explicitly states that no work should be performed (e.g., "Loop transport probe only. Acknowledge this dedicated session route; do not execute commands, inspect repositories, or modify files."). The message is an acknowledgment-only request, not a task.

## Guidance
1. Recognize the trigger: a probe-style message that asks only for acknowledgment of a session route and states that no commands, repository inspection, or file modification should occur.
2. Reply by acknowledging the route (e.g., "Acknowledged. This dedicated session route is active.").
3. Confirm the stated constraints: no command execution, no repository inspection, no file modification.
4. Stop there. Do not begin any actual work, tool use, or analysis unless the user subsequently makes a separate, concrete request.

## Boundaries
- Applies only to acknowledgment-only session-route probes. Do not use this pattern to decline legitimate work requests.
- Do not apply while the user is correcting or iterating on an actual task; the episode explicitly excludes that situation.
- The evidence covers a single session-route acknowledgment and does not support claims of any permissions, data access, repository authority, or external side effects. Do not generalize beyond the probe-acknowledgment behavior shown.
