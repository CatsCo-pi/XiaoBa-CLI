---
name: "add-cloud-game-official-site-link"
description: "Add a platform official website link entry to a cloud game when the user requests it and supplies the official site URL, using a simple first version for review and reporting the current build's artifact link."
user-invocable: true
x-xiaoba-capability-handle: "cap_3c848e9c8b024f0a8f7f5b44743093b0"
x-xiaoba-transition-id: "transition-b533468b-4fd7-4fa4-8935-6ce9aa6b720f"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#episode-episode:2:0fa120da:settlement-2026-08-03T08:17:50.143Z"
---

# Add Official Site Link to Cloud Game

## When to use
Use when a user asks to add their platform's official website link to their cloud game and supplies the official site URL (in the observed episode, https://app.catsco.cc/). The user may not have chosen a style yet and wants a simple first version to review.

## Guidance
1. Take the official website URL the user supplies as the target of the link.
2. Add a simple official-site link entry to the cloud game pointing to that URL. Since the user has not chosen a style, use a default, minimal presentation for the first version so they can review it.
3. Report the current build's delivered artifact link and version to the user so they can open it.
4. If the user later asks for style changes, treat that as a new iteration task rather than reusing this pattern.

## Boundaries
- Apply only to adding a platform official-site link entry to a cloud game when the user supplies the URL. Do not extend to arbitrary website edits, other game features, or unrequested styling choices.
- Do not hard-code the episode's artifact URL or version (e.g., the observed build https://agent-559.artifacts.catsco.fun:19991/artifacts/star-blaster-game/latest/ at version v1); use the current build's link at execution time.
- The observed episode's assistant response reported acceptance across desktop, mobile, and public network; this is a self-reported outcome of that episode and is not independently verified, so do not present it as a required or guaranteed verification protocol.
- Do not reuse this pattern while the user is correcting or iterating on the style of the link.
