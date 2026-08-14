---
name: "explain-catsco-link-button-provenance"
description: "Explain the provenance of the link button in the CatsCo chat artifact: its style was assistant-designed and its link target (CatsCo official website) was user-supplied, without overclaiming skill constraints."
user-invocable: true
x-xiaoba-capability-handle: "cap_17b5c1c80c0643c3a7c1d2cdc07c4431"
x-xiaoba-transition-id: "transition-96c66432-6f88-462c-9298-2198cf1595e3"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-6:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:6:ec7e5a9a:settlement-2026-08-04T05:44:11.637Z"
---

# Explain CatsCo Link Button Provenance

## When to Use
Use when the user asks about the provenance of the link button in the CatsCo chat artifact — in particular, whether its style or its link target was the assistant's own choice or mandated by a skill.

## Guidance
- For this CatsCo link button, state that the button style was the assistant's own design decision (as observed in the episode).
- For the link target, state that the link address points to the CatsCo official website, which was previously provided by the user; it is user-supplied content, not invented by the assistant.
- Do not assert skill-internal constraints as verified fact. The episode's assistant response stated that the loaded skill did not mandate this link and only regulated publishing and HTTPS verification, but that claim was not independently verified; treat it as a prior statement rather than confirmed fact.

## Boundaries
- Applies only to provenance questions about the observed CatsCo chat artifact link button; do not generalize to other buttons, artifacts, or publishing tasks.
- The design and link facts above are specific to this artifact; do not claim they hold for other artifacts or tasks.
- Do not reuse the pattern while the user is correcting or iterating on the task.
- Derived from a single completed turn; keep responses narrow.
