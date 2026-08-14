---
name: "install-local-skill-version"
description: "Find and install/upgrade a newer version of a skill the user indicates exists locally, including resolving the actual skill name, verifying the target version, backing up the current version, running the skill's self-check, and reporting rollback availability."
user-invocable: true
x-xiaoba-capability-handle: "cap_bac7aa04bcb44fc6858834536456cc7f"
x-xiaoba-transition-id: "transition-d8f7ae3b-2e0d-4fa4-b265-a82794166511"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:2:5957a12f:settlement-2026-07-31T13:03:26.588Z"
---

# Install / Upgrade a Local Skill Version

## When to Use
Use when the user asks you to find and install a newer version of a skill that they say exists locally, for example: "我本地有新版的artifact skill，是1014版本的，你找一下然后装一下" ("I have a new version of the artifact skill locally, version 1014 — find it and install it").

Do not reuse this pattern while the user is still correcting or iterating on the request.

## Guidance
1. **Resolve the actual skill identity before acting.** The user may refer to a skill by a colloquial name (in the evidence, "artifact") that differs from the registered skill name (in the evidence, "image-asset-generator"). Confirm which real skill is meant before installing.
2. **Verify the target version.** The user's version token (in the evidence, "1014") may not match the release version format (in the evidence, "1.0.14"). Confirm the mapping against the version actually available locally; do not assume equivalence.
3. **Back up the currently installed version before upgrading** so the old version can be restored if needed.
4. **Install/upgrade to the new version and run the skill's own self-check** to verify the installation.
5. **Report the result**, including which skill was upgraded, the version change, and the rollback path (the backed-up old version). If verification fails, restore the backup rather than leaving a broken install.

## Boundaries
- Applies only to finding and installing/upgrading a skill version the user indicates exists locally. It does not cover other installation types (dependencies, system packages, external services) without further evidence.
- Derived from a single completed episode; treat a prior install's success as self-reported unless re-verified in the current task.
- Never guess that a colloquial skill name or shorthand version token equals the real name/version — verify against the actual local skill before acting.
