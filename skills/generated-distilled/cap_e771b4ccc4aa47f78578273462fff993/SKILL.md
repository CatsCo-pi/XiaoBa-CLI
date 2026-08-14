---
name: "video-click-to-open-preview"
description: "When changing or restoring how a video attachment is displayed in the cats-company chat, follow the established click-to-open preview interaction instead of regressing the video to an attachment card."
user-invocable: true
x-xiaoba-capability-handle: "cap_e771b4ccc4aa47f78578273462fff993"
x-xiaoba-transition-id: "transition-301fb98e-bc75-463b-834a-e32f52d32279"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-01/catscompany_cc_group_grp_1163.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-01/catscompany_cc_group_grp_1163.jsonl#episode-episode:1:09d82a86:settlement-2026-08-01T17:13:13.696Z"
---

# Video Click-to-Open Preview

## When to use
Use when a task involves changing, restoring, or reviewing how a video attachment is displayed in a chat message in the cats-company codebase, especially when the user signals that the video should not be rendered as an attachment card.

## What the user expects
In the observed session, the user corrected an earlier interpretation: the video must **not** be restored as an attachment card. The intended interaction is that clicking the video thumbnail opens a preview/modal player. The user pointed to an earlier PR that established this click-to-open preview behavior.

## Decision rule
- Before implementing or restoring video display, locate the repository's established video interaction (click-to-open preview) in prior PRs; do not assume an attachment-card layout.
- Do not regress the click-to-open preview interaction when fixing video display behavior.
- If a prior change mistakenly merged the wrong behavior, base the fix on the latest main branch and submit a new pull request.

## Verification and access boundaries
- Report test and build status only when actually observed. The session's claim of "108 tests and production build passed" was reported but not independently evidenced in the shard; do not carry it forward as fact.
- Do not inherit repository write, merge, or CI privileges from the episode. Require explicit current authorization and an available login state before modifying code, running builds, or opening pull requests.
- PR numbers #113/#133/#138 are session-reported facts. Verify the actual PR state and the established interaction in the repository at execution time; never hard-code these numbers or counts.

## Boundaries
- Derived from one completed agent turn; narrow to the video click-to-open preview interaction in this codebase.
- Do not generalize to arbitrary attachment or media display changes, or to other repositories.
- Use this for a new task matching the same user-facing capability; do not treat an in-progress user correction as a trigger to re-apply it.
