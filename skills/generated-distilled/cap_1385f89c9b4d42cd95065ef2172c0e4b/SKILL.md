---
name: "ping-url"
description: "Perform a reachability (ping) check on a user-provided HTTPS URL and report the HTTP status code, response time, and downloaded byte count in the user's language."
user-invocable: true
x-xiaoba-capability-handle: "cap_1385f89c9b4d42cd95065ef2172c0e4b"
x-xiaoba-transition-id: "transition-f4119394-b713-488b-aed5-e93546385759"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-10/catscompany_cc_group_grp_1433.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-10/catscompany_cc_group_grp_1433.jsonl#episode-episode:2:be7a184e:settlement-2026-08-10T06:40:40.476Z"
---

# Ping a URL (Reachability Check)

## Trigger
Apply when the user asks to "ping" a URL — e.g., in Chinese, "为我ping下 <URL>" — meaning they want a reachability/availability check of that address over HTTPS.

## Input requirements
- The user must provide the full URL including the scheme and port (e.g., `https://agent-559.artifacts.catsco.fun:19991/artifacts/ctyun-monitor-dashboard/latest/`).
- If the URL is ambiguous or incomplete, ask the user for the full address before proceeding.

## Procedure
1. Perform an HTTPS request (e.g., GET) against the provided URL.
2. Observe the HTTP status code returned (e.g., 200 OK).
3. Measure the response time of the request.
4. Record the size of the downloaded content in bytes.

## Report format
Report the result in the user's language, following the observed pattern:
- State whether the address is reachable (e.g., "地址可达").
- Report the HTTP status code (e.g., "HTTPS 请求返回 200 OK").
- Report the measured response time (e.g., "响应约 0.168 秒").
- Report the downloaded byte count (e.g., "下载 2676 字节").

Response time and byte count are per-request observations; report the values actually measured in the current run rather than reusing prior numbers.

## Boundaries
- Applies only to reachability checks of a user-provided URL over HTTPS. Do not extend to arbitrary network scanning, port scanning, credential handling, or deeper endpoint diagnostics not evidenced here.
- Do not use this pattern while the user is correcting or iterating on the task.
- This pattern does not assume access to authenticated endpoints, private resources, or permissions beyond what the current session authorizes.
- Derived from a single completed episode; keep responses scoped to the observed reachability check.
