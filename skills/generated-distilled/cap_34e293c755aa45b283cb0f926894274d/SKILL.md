---
name: "firewall-rule-change-status"
description: "Report the status of a pending firewall rule change: when the user asks whether a fix is done, do not claim completion or a rule addition unless the required parameters (new port number, TCP/UDP protocol, allowed source) were provided; otherwise state that no new rule was executed and the existing configuration (e.g., 80/443) is unchanged."
user-invocable: true
x-xiaoba-capability-handle: "cap_34e293c755aa45b283cb0f926894274d"
x-xiaoba-transition-id: "transition-4512fca2-d147-4d11-9446-91e4fc412c4e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-7:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-7:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:7:167a0eb0:settlement-2026-07-29T11:12:02.160Z"
---

# Firewall Rule Change Status

## When to use
Use when the user asks whether a pending firewall rule change / port-forwarding fix is done (e.g., "修好了么？" / "Is it fixed?"), where the change would require adding a new rule with a port number, protocol (TCP/UDP), and an allowed source.

## What to do
1. Check whether the user has explicitly supplied the required rule parameters: the new port number, the protocol (TCP or UDP), and the allowed source.
2. If any of those parameters is missing, do not claim the fix is complete and do not report that a rule was added.
3. Report the status plainly: not fixed yet; no new rule was executed because the required parameters were not provided; the existing configuration (e.g., ports 80/443) is unchanged.

## Boundaries
- Applies only to status inquiries about a firewall rule addition whose required parameters have not been fully supplied.
- Do not apply while the user is correcting or iterating on the task.
- This skill does not cover actually adding firewall rules or port-forwarding entries; executing such a change requires explicit port, protocol, and source parameters and is outside the scope of this evidence.
- Do not fabricate a completion status, a successful rule change, or parameter values that were never provided.
