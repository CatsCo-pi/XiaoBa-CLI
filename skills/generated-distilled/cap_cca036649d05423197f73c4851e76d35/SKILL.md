---
name: "catsco-footer-stacking-order"
description: "Correct the CatsCo public page footer stacking order so the disclaimer sits above the black CatsCo footer and the black footer is the last page element, then verify the public page at 630px and 390px widths."
user-invocable: true
x-xiaoba-capability-handle: "cap_cca036649d05423197f73c4851e76d35"
x-xiaoba-transition-id: "transition-d4c4a225-63cc-4b5f-ab71-7668364cb141"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:1:c166334d:settlement-2026-08-04T09:51:54.867Z"
---

# CatsCo Footer Stacking Order

## When to use
Use when a user reports that the black footer on the CatsCo public page is not at the very bottom (for example, "shouldn't the black one be at the very bottom?") or that the disclaimer/footer ordering is wrong.

## What to do
1. Acknowledge the ordering problem before changing anything.
2. Fix the stacking order so that:
   - The disclaimer sits above the black footer.
   - The black CatsCo footer is the last element on the page.
3. Publish the corrected page version.
4. Verify the public page renders correctly at 630px and 390px widths as part of the task.

## Boundaries
- Applies only to the CatsCo public page footer ordering; do not extend to other pages or unrelated components.
- Do not reuse this pattern while the user is still correcting or iterating on the same task.
- The episode's claim that the 630px and 390px public pages were verified was not independently corroborated in the available evidence; re-verify the widths in each new task instead of assuming prior verification.
- This guidance is based on a single completed turn and may not generalize beyond the CatsCo footer ordering scenario.
