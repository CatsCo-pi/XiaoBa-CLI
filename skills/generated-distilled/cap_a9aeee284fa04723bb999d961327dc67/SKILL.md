---
name: "diagnose-slow-git-clone-network-path"
description: "Diagnose unexpectedly slow Git clone transfers by identifying the actual execution host and comparing protocol and network-path evidence before assigning a cause."
user-invocable: true
x-xiaoba-capability-handle: "cap_a9aeee284fa04723bb999d961327dc67"
x-xiaoba-transition-id: "transition-406fbac9-3559-49ef-8de0-7b709d9b6282"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:4:6827dd3f:settlement-2026-07-27T10:45:36.232Z"
---

# Diagnose Slow Git Clone Network Paths

Use this guidance when a Git or GitHub clone is unexpectedly slow and the user suspects the connection path, SSH routing, or a difference between the machine performing the clone and another better-connected environment.

## Guidance

1. Identify where the clone actually runs. Do not assume that connectivity available in another environment describes the execution host.
2. Separate observations from causes. Record current facts such as the execution host, protocol, destination, and measured transfer rate, but treat network routing, repository size, and protocol behavior as hypotheses until compared.
3. Before attributing the slowdown, compare HTTPS and SSH from the same execution host under reasonably similar conditions.
4. Check relevant network indicators, including latency or packet loss and whether a proxy changes the route or throughput.
5. Explain conclusions proportionally to the measurements. If those checks have not been performed, say that the cause cannot yet be determined rather than declaring that the repository size or network route is responsible.
6. If the user corrects the assumed execution environment or causal explanation, acknowledge the correction and reassess from the corrected facts instead of carrying forward the earlier diagnosis.

## Boundaries

- This guidance is limited to diagnosing slow Git clone transfers where host, protocol, routing, or proxy differences may matter.
- Do not reuse an episode-specific host name, transfer rate, access state, or diagnosis as a default for a new task.
- Do not claim access to local session logs or other machines. Use only measurements and environment details available in the current task.
- A completed interaction without a contradiction does not independently verify a technical root cause.
