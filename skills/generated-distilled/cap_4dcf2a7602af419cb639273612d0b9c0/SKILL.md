---
name: "expose-monitoring-dashboard-publicly"
description: "Safely plan and audit exposing a monitoring dashboard on a public port (e.g., 19990): preserve the existing root service, bind the backend to loopback, deploy no secrets, validate and rollback, and only claim completion with actual execution evidence."
user-invocable: true
x-xiaoba-capability-handle: "cap_4dcf2a7602af419cb639273612d0b9c0"
x-xiaoba-transition-id: "transition-7c5f6d1b-00c7-4e28-9b75-14bcdfa578b7"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#turn-3:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1085.jsonl#episode-episode:3:98e99317:settlement-2026-07-30T06:46:56.511Z"
---

# Expose Monitoring Dashboard on a Public Port (public-entry audit)

## When to use
- The user explicitly asks to open a port (e.g., 19990) on a specific host and expose a monitoring dashboard for viewing.
- Use only for this bounded task. Do not generalize to arbitrary services, arbitrary exposure requests, or other deployment types.

## Required authorization
- Require explicit current authorization from the requester for that host and for the network exposure before any stateful action.
- Do not inherit access, host privileges, or credentials from prior sessions; re-confirm current login state and permissions.
- Do not handle or deploy secrets (SSH passwords, AK/SK, private keys, authorization headers) inside the dashboard.

## Establish inputs and before-state
- Instance/host, region, public IP, and existing public port.
- Existing root service on that port and its upstream.
- Proxy (e.g., Caddy) active state and listening address.
- External probe: TCP port open; HTTP status on repeated attempts.
- Record the existing root response size and a stable digest (e.g., SHA-256) as the regression baseline.

## Desired topology (decision rules)
- Preserve the existing root service on the existing public port.
- Bind the dashboard backend only to loopback (e.g., 127.0.0.1:3990).
- Add only a dedicated reverse-proxy route (e.g., /monitor/) while retaining the existing root upstream.
- Collect guest metrics from local read-only operating-system interfaces.

## Risk acknowledgment
- Exposing monitoring data on a public IP without authentication is an information-disclosure risk. Confirm explicit authorization and consider authentication; do not present unauthenticated exposure as a finished or recommended state without surfacing this risk.

## Planned delta (execute only with current authorization and login state)
1. Upload the reviewed dashboard source without tests, local credentials, or caches.
2. Add a guest/local configuration for the instance.
3. Install a systemd unit bound to the loopback port.
4. Back up the existing proxy configuration (timestamped).
5. Add only the dedicated reverse-proxy route, retaining the existing root upstream.
6. Validate the proxy configuration before reload; then re-read service and listener state.
7. Verify the root endpoint digest is unchanged and the new route returns fresh metrics.

## Rollback
- Restore the timestamped proxy configuration backup and reload.
- Stop and disable the dashboard service.
- Remove only dashboard-specific resources.
- Re-run root endpoint and listener probes.

## Completion honesty
- In the source episode, the recorded delivery only created a 44-line public-entry audit document; the deployment, reload, probes, and verification were labeled as a planned delta and were not executed in the recorded turn.
- Do not claim the dashboard is publicly available, has live data, passed acceptance, or that the root service is unchanged unless actual execution, probe, and configuration evidence exists.
- Settlement (no contradiction before the deadline) is not proof of deployment success.

## Boundaries
- Derived from a single AgentTurn; may not generalize.
- Do not apply while the user is correcting or iterating on the task.
- Never present uncorroborated endpoint claims as completed work.
