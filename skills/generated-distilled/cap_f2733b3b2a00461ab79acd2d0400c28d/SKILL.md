---
name: "test-current-execution-route-speed"
description: "Test the currently serving execution route for latency, packet loss, HTTPS throughput, and optionally shallow-clone time while verifying worker identity and keeping results from different runs separate."
user-invocable: true
x-xiaoba-capability-handle: "cap_f2733b3b2a00461ab79acd2d0400c28d"
x-xiaoba-transition-id: "transition-49cfc6fd-28c7-4627-bd7c-b5b8f571fbab"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:5:e5c1040c:settlement-2026-07-27T10:47:58.729Z"
---

# Test Current Execution Route Speed

Use this skill when the user asks to test the speed or network performance of the execution route currently serving their task.

## Preconditions

- Confirm that the current session is authorized and able to access the network, test endpoint, and—if a clone test is requested—the repository.
- Establish which execution worker or route is actually running the test. Do not infer that identity from a previous run.
- Establish the test targets and parameters available for this run. If endpoints, repository, payload sizes, or sampling requirements are material but unspecified, ask for them or disclose the limitation.

## Procedure

1. Identify the current execution worker and route before attributing any measurements.
2. Run only the checks that are currently authorized and available. The evidenced check categories are:
   - latency;
   - packet loss;
   - HTTPS throughput;
   - elapsed time for a real shallow clone.
3. Keep results from different workers, routes, and runs separate. Do not attribute an earlier slow result to the current route unless the execution identity is verified.
4. Report the measured values together with the worker or route tested and a concise assessment of whether the current route appears normal.
5. State any missing methodology or environmental controls that limit reproducibility or comparison.

## Boundaries

- Apply only to a new request for the same current-route speed-test capability; do not invoke it as a substitute for handling an active correction or iteration.
- Never reuse the episode’s worker names, measurements, endpoints, or timing as defaults for a later test.
- Do not claim access to infrastructure, scheduling information, networks, or repositories unless that access is currently authorized and available.
- Do not present measurements from another worker or route as measurements of the user’s current route.
