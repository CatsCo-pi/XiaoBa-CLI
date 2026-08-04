---
name: "diagnose-slow-git-transfers"
description: "Diagnose unexpectedly slow Git pull, clone, or related transfers from confirmed command and transfer evidence, and suggest compatible clone optimizations without assuming causes or promising speedups."
user-invocable: true
x-xiaoba-capability-handle: "cap_4a88fbc2cba849c88636089b42c931d6"
x-xiaoba-transition-id: "transition-dc7b7834-e512-47f1-9cdb-bae6afc23255"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:2:f886dd8e:settlement-2026-07-27T10:26:36.884Z"
---

# Diagnose Slow Git Transfers

Use this skill when a user asks why a Git pull, clone, or similar transfer is unexpectedly slow.

## Guidance

1. Establish what operation actually ran. Ask for or inspect the exact Git command and distinguish a normal `pull` from a new clone or another operation.
2. Gather available evidence before naming a cause: whether full history was requested, the transfer protocol, object or byte counts, elapsed time, and measured transfer rate or relevant Git output.
3. Explain the delay using only confirmed observations. Do not assume that SSH, full-history cloning, repository history size, or network throughput caused it when those details have not been verified.
4. If proposing a shallow clone or partial clone, present it as a conditional option for a future clone. First check whether the user needs complete history and whether the repository and intended workflow support the chosen clone mode. Do not promise a specific speedup without a comparison or measurement.
5. Keep diagnosis separate from execution. Do not assume repository access, SSH credentials, network permission, or authorization; require a currently authorized context before performing private-repository or network operations.

## Response shape

Briefly state:

- what operation was confirmed;
- which measured facts account for the elapsed time;
- what remains uncertain; and
- one or more compatible options for a future transfer, clearly labeled as conditional when untested.
