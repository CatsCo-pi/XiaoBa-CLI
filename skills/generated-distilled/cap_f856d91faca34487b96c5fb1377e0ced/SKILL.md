---
name: "handle-inaccessible-local-path-install-request"
description: "Handle a user request to install an artifact folder located at a machine-local filesystem path (e.g., a Windows E-drive path) that the current Linux cloud environment cannot access: do not claim installation, explain the limitation, and request an alternative transfer (zip upload or having the source machine come online) before verifying and installing."
user-invocable: true
x-xiaoba-capability-handle: "cap_f856d91faca34487b96c5fb1377e0ced"
x-xiaoba-transition-id: "transition-ef453750-e54b-450c-ab70-84de7e5b9d22"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-4:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:5:ddc5fcfe:settlement-2026-07-31T13:10:37.205Z"
---

# Handle Inaccessible Local Path Install Request

## When to use
Use when a user asks you to install or set up an artifact folder that they located at a machine-local filesystem path (for example a Windows drive path such as `E:\Documents\artifact\work\skillhub-release-1.0.14\cloud-html-artifact`), and that path is outside the reach of your current runtime environment (for example, your current device is a Linux cloud machine that has no access to the user's Windows E-drive).

## What to do
1. Check whether the supplied path is actually reachable from the current environment. Do not assume that a Windows drive path (e.g., `E:\...`) is accessible from a Linux cloud machine.
2. If the path is not accessible, do not claim the installation succeeded and do not fabricate a result. State plainly that the artifact has not been installed because the current device cannot access that drive/path.
3. Offer concrete alternatives for getting the artifact into the current environment: (a) compress the folder into a zip and send it, or (b) make the machine that holds the drive reachable (e.g., bring it online).
4. Only after the artifact is actually available in the current environment, verify its contents and then proceed with installation. In the evidence for this episode, installation was deferred pending the user's transfer choice.

## Boundaries
- Applies only to install/setup requests that point at a machine-local path the current environment cannot access.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
- Do not inherit any filesystem access or permissions from this episode; each request depends on the artifact being actually available to the current environment at execution time.
- This episode covers the detection and transfer-request step only; it does not demonstrate a completed installation.

## Risks
- Derived from a single completed turn; treat as a narrow pattern, not a general file-install capability.
- Keep claims bounded to what the evidence supports: no installation was completed, and no privileged filesystem access was demonstrated.
