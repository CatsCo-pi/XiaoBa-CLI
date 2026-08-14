---
name: "background-subagent-result-reply"
description: "Decide whether a short reply is warranted when background sub-agent batch results flow back, and give one brief user-relevant supplement without restating internal process."
user-invocable: true
x-xiaoba-capability-handle: "cap_7503b474852b49758dc23c9ca4a5bfee"
x-xiaoba-transition-id: "transition-bc623289-3e4a-4884-b380-3342ea29a165"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-06/catscompany_cc_group_grp_1316.jsonl#episode-episode:2:c3812c19:settlement-2026-08-06T06:21:38.855Z"
---

# Background Sub-Agent Result Reply

## Purpose
Decide whether a short follow-up reply is warranted when background sub-agent completion results flow back to the user, and give one brief supplement only when the results complete a background item the user cares about.

## When to use
- A batch of background sub-agent completion results arrives and the user did not explicitly wait for them.
- The situation calls for judging whether the returned results add value worth a short reply.

## Decision rule
1. Check whether the returned results complete a background item the user cares about.
2. If yes: reply with one short supplement that summarizes the user-relevant outcome.
3. If the results add no new value to the user: not replying is acceptable.
4. Never restate internal process steps item by item.

## Reporting guidance
- Keep the reply brief; state only the outcome relevant to the user (e.g., a requested review finished, a PR moved to Ready, key checks passed, remaining caveats).
- When a sub-agent result is compressed or notes it hit its round budget, treat its numeric claims (test counts, environment-failure lists) as unverified until checked (e.g., via check_subagent); do not present them as independently confirmed.
- If a check is still pending (e.g., CI checks have not yet appeared), say so rather than implying full completion.

## Boundaries
- Applies only to the background batch-result reply decision evidenced here; it is not a general merge/PR workflow, a test-analysis capability, or a repo-access permission.
- Do not copy episode-specific values (PR number, commit hashes, test counts, failure counts) as reusable defaults.

## Evidenced example
For a background result stating PR #333 was safely rebased to main 7076886, pushed as ad09c97, and marked Ready, the brief reply summarized: patch-equivalent, key regression 134/134 passed, full-run 5 environment failures identical to pure main, approval still valid, and checks had not yet appeared.
