---
name: "diagnose-slow-git-clone"
description: "Diagnose unexpectedly slow initial Git clones using current transfer evidence and evaluate shallow cloning with blob filtering when reduced history or content is acceptable."
user-invocable: true
x-xiaoba-capability-handle: "cap_376172b11aa94ac6946f58cccb74de6b"
x-xiaoba-transition-id: "transition-fecf2bb1-d727-4dbc-84ac-ddda18f3e4c1"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:3:89d6b0fa:settlement-2026-07-27T10:41:02.680Z"
---

# Diagnose Slow Initial Git Clones

Use this Skill when a user asks why an initial Git repository clone is unexpectedly slow, including when the request is a follow-up or correction asking for the cause.

## Guidance

1. Identify the exact Git operation whose duration is being questioned. Distinguish the initial clone path from later `pull` or worktree operations rather than assuming that they share a bottleneck.
2. Check whether the clone requested complete history and file contents. Use current command output, transfer information, timing, and repository state when available; do not reuse previously reported transfer sizes, throughput, or duration.
3. Explain the possible cause in terms of the selected operation, the data it appears to transfer, the observed transfer rate, and the elapsed time. If current evidence is incomplete, label the diagnosis as a hypothesis rather than a confirmed finding.
4. If complete history or all historical file contents may be unnecessary, evaluate shallow cloning with blob filtering as an option. First establish the task’s history and content requirements, explain the resulting limitations, and, when feasible, use current Git output or a bounded comparison before claiming that this option will improve performance.
5. Before performing another remote clone, require current repository authorization, outbound network availability, and a usable login or credential state. Do not request, expose, or retain plaintext secrets or verification codes.

## Boundaries

- Apply only to diagnosing the performance of an initial Git clone; the request may be either a new task or a follow-up.
- Do not claim that `pull`, worktrees, SSH, or the remote host is or is not the bottleneck without current evidence.
- Do not hard-code the episode’s reported transfer size, throughput, or duration.
- Do not present shallow cloning with blob filtering as a guaranteed or default remedy; assess task requirements and available evidence first.
- Do not perform remote or credential-dependent operations without current authorization and an available login state.
