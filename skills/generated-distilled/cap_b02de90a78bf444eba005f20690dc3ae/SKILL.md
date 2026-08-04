---
name: "list-current-skills"
description: "Discover, verify, and report the currently available Skills from the authoritative registry, optionally delivering the verified inventory as an appropriate file."
user-invocable: true
x-xiaoba-capability-handle: "cap_b02de90a78bf444eba005f20690dc3ae"
x-xiaoba-transition-id: "transition-a0a59271-c442-4e13-9a21-f6d9404acc69"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1048.jsonl#turn-1:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1048.jsonl#episode-episode:1:d19575be:settlement-2026-07-28T03:16:24.229Z"
---

# List Current Skills

Use this Skill when the user asks which Skills are currently available.

## Procedure

1. Query the single authoritative Current Skill Registry at execution time. Do not rely on a previously generated list, remembered names, or counts from an earlier request.
2. For each discovered Skill, verify that its directory exists and that the Skill is currently active or enabled before including it.
3. Present the verified current inventory clearly and include the observation time so the user knows when the list was checked.
4. If a file or PDF is appropriate for the current request, create and deliver it only after gathering and verifying the current inventory. Use a delivery tool such as `send_file` only when that tool and the required target access are currently available.

## Boundaries

- Never hard-code the number or names of available Skills from a prior episode or artifact.
- Do not claim document details, contents, page count, coverage, or QA status unless they were directly generated or inspected during the current task.
- Apply this only to requests for the currently available Skill inventory.
- Do not assume file-read or chat-delivery privileges.
