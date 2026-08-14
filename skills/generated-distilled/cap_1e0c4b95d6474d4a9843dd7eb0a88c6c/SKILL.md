---
name: "tianyi-cli-aksk-management"
description: "Prefer least-privilege AK/SK credentials with the Tianyi CLI over OpenCLI console browser sessions when managing Tianyi cloud resources, per the user's stated preference."
user-invocable: true
x-xiaoba-capability-handle: "cap_1e0c4b95d6474d4a9843dd7eb0a88c6c"
x-xiaoba-transition-id: "transition-24e985db-f62c-4fe5-a6a1-979ff569cc56"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:3:7654b434:settlement-2026-07-29T10:36:27.639Z"
---

# Tianyi CLI AK/SK Management Preference

## When to use
Use when a user asks how cloud resources are being managed, or states a preference for how Tianyi (天翼) resources should be managed — specifically when the choice is between an OpenCLI console browser session and creating AK/SK credentials managed through the Tianyi CLI.

## What to do
- Acknowledge the current operating method (e.g., OpenCLI console browser session) and the user's stated preference for the alternative.
- Follow the user's stated preference as a decision rule: prefer least-privilege AK/SK credentials with the Tianyi CLI over browser-session-based OpenCLI operation.
- Do not default back to browser-session-based OpenCLI operation when the user has requested AK/SK plus Tianyi CLI management.
- Confirm the intended transition with the user before making any credential or configuration changes.

## Boundaries
- This evidence records a stated preference and an intention to switch; it does not corroborate that AK/SK were actually created, that the Tianyi CLI was configured, or that browser-session dependence was stopped.
- Do not create credentials, configure CLI profiles, or perform cloud operations without explicit current authorization and an available login/credential state. Never handle verification codes or plaintext secrets.
- Do not inherit any permissions, account scope, or access from this episode; the evidence does not establish which permissions, credential storage controls, or account scope would apply.
- Do not reuse this pattern while the user is correcting or iterating on the task.
