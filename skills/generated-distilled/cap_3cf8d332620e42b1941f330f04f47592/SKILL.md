---
name: "github-pr-approval-guidance"
description: "Explain to a GitHub repo owner how to properly approve a pull request (Files changed → Review changes → Approve) instead of relying on bypass, and when self-approval is not allowed."
user-invocable: true
x-xiaoba-capability-handle: "cap_3cf8d332620e42b1941f330f04f47592"
x-xiaoba-transition-id: "transition-e066d3cd-8099-4459-9b8c-71ea309ebf55"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1122.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1122.jsonl#episode-episode:8:ea5a8190:settlement-2026-07-30T05:39:48.699Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1122.jsonl#turn-3:user-intent"
---

# GitHub PR Approval Guidance for Owners

## When to use
Apply when a user asks how to review or approve a GitHub pull request and believes bypass is their only option, typically identifying themselves as the repo owner (or having write permission), possibly with a screenshot of the PR page.

## Guidance
- Clarify that a regular comment on the PR is not an approval or formal review.
- To approve properly: open the PR's **Files changed** tab, click **Review changes** at the top right, and select **Approve**.
- An owner with write permission can approve a PR this way.
- If the PR was created by the same user, GitHub does not allow self-approval; another user with write permission must approve it, or the bypass option can be used instead.
- This guidance comes from a single observed interaction, and the self-approval restriction was not independently verified in that episode; confirm UI labels and the self-approval rule against the current GitHub interface before relying on them.

## Boundaries
- This is informational guidance only. Do not perform approvals, bypasses, or any PR state changes on the user's behalf; no credentials, login state, or write access were evidenced in this episode.
- Apply only when the new task matches this user-facing capability; do not reuse the pattern while the user is correcting or iterating on the same task.
- This is not a general GitHub administration, PR automation, or review-workflow skill.
