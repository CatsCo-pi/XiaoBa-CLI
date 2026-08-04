---
name: "revise-pr-description-for-expanded-scope"
description: "Revise a pull request description when implemented work has expanded beyond its prior stated scope, while preserving supported boundaries, verification status, and security constraints."
user-invocable: true
x-xiaoba-capability-handle: "cap_03edc7b9cba34fe2a3e12df207708f88"
x-xiaoba-transition-id: "transition-99967e1b-54fe-4ae8-b91a-a1add681f8c7"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1050.jsonl#turn-10:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1050.jsonl#episode-episode:10:f108ae87:settlement-2026-07-29T03:51:44.430Z"
---

# Revise a PR Description After Scope Expansion

Use this Skill when a pull request description has become narrower than the implementation and needs a revised, accurate body.

## Procedure

1. Identify the newly included work and every affected user-facing surface from the available task context. Do not infer features or outcomes that are not evidenced.
2. Rewrite the opening summary so it states the expanded scope directly. If a change benefits multiple access modes or surfaces, name each one rather than presenting the change as exclusive to only one mode.
3. Organize the description by major workstream. Where relevant, include separate sections for:
   - implemented behavior;
   - configuration requirements;
   - operational or security constraints;
   - capability boundaries and explicitly excluded features;
   - verification completed and validation still outstanding.
4. Preserve important limitations. For example, distinguish a cached application shell and offline notice from complete offline functionality, and list excluded offline features rather than implying they exist.
5. For credential-sensitive configuration, name only the required configuration variables supported by the task context. State that private material must be supplied through deployment secrets and must not be committed; never include secret values.
6. Report tests and checks only when supported by available results. If the context contains a written claim without underlying command output, present it as reported rather than independently verified.
7. Distinguish simulated validation from real-environment validation. Do not describe headless browser or touch simulation as physical-device acceptance testing; retain any recommendation for real HTTPS and physical-device checks.
8. Write the proposed PR body to a local artifact when that is the available operation. Do not claim that the remote pull request was updated unless the platform update itself succeeds and is confirmed.

## Boundaries

- This Skill revises a PR description to match an expanded implementation scope; it does not establish that the implementation, tests, deployment, or remote PR update succeeded.
- Do not inherit repository access, credentials, login state, branch names, commit identifiers, test counts, or project-specific policies from prior work.
- Publishing to a remote PR requires current authorization, an available authenticated state, and confirmation of the resulting remote description.
- If scope details are still being corrected, incorporate the latest confirmed details before treating the description as final.
