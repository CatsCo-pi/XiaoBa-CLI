---
name: "diagnose-port-unreachable-after-security-group-open"
description: "Diagnose why a TCP port remains unreachable from the public network after its rule was opened in the instance's dedicated security group (service not listening or local firewall blocking), and state the follow-up server-side check."
user-invocable: true
x-xiaoba-capability-handle: "cap_ff694fcf353d4655bd0fd58c3f82b001"
x-xiaoba-transition-id: "transition-f27ee796-fae4-410a-92df-4a20c1894446"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-6:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:6:76e56f9f:settlement-2026-07-29T14:56:59.710Z"
---

# Diagnose Port Unreachable After Security Group Rule Is Opened

## Purpose
Explain and diagnose why external clients still cannot reach a TCP port on a cloud instance even after that port's rule has been opened in the instance's dedicated security group, and state the follow-up server-side check.

## When to apply
Apply when a user reports that an external connectivity test to a specific TCP port (e.g., 8443) still times out after a security group rule for that port has been confirmed open in the instance's dedicated security group (shared group untouched), and the user asks what that means (e.g., whether the port is usable).

## Interpretation
- A cloud security group is only one layer of network access control. Opening a rule in the instance's dedicated security group does not by itself guarantee the port is reachable from the public network.
- When external testing still times out after the security group rule is open, the remaining blockers are inside the instance:
  1. The service intended for that port may not be started, so nothing is listening on it.
  2. The instance's local firewall may still be blocking the port.
- The direct answer to the user: yes, the port is currently unreachable from the public network and not usable until the instance-side cause is fixed.

## Next step
- Log into the server to check whether the service is listening on the port and whether the local firewall allows the port, then fix the discovered cause.
- Do not claim the service was started or the firewall was changed: this episode establishes the diagnosis and the follow-up action, not the final resolution state.

## Boundaries
- Applies only when the security group rule for the port is already confirmed open and the external test still times out.
- Does not cover security group rule creation or editing; the rule is treated as already opened.
- Does not assume current server access or credentials; require explicit authorization before any login or change.
- Does not generalize to other protocols, ports, or environments beyond what the evidence supports.
