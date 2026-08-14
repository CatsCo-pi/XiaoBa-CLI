---
name: "describe-catsco-footer-bar"
description: "Helps users identify and understand the black footer bar at the bottom of the CatsCo website: it is the default black footer with \"CatsCo 官网和说明\" text on the left, an arrow on the right, and clicking the whole bar opens the official site in a new tab."
user-invocable: true
x-xiaoba-capability-handle: "cap_6d9f08ebbb31463db05e101e17e1fdf8"
x-xiaoba-transition-id: "transition-e58c835a-9308-4351-853e-ceb73deb0adc"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-8:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-8:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:8:7f685b7d:settlement-2026-08-04T05:53:49.193Z"
---

# Describe CatsCo Footer Bar

## Purpose
Help users identify and understand the black footer bar at the bottom of the CatsCo website, typically when they are unsure which page element is being discussed and ask whether a given element is the one in question.

## When to use
- The user asks about the bottom element of a CatsCo page (for example, "I don't quite understand what you described — is it the thing that looks like this now?").
- The user wants to know what the dark horizontal bar at the very bottom of the page is.

## What to do
Confirm that the element in question is the black horizontal bar at the very bottom of the page. It is the site's default black footer form.

Describe it as follows:
- Left side: text reads "CatsCo 官网和说明" (CatsCo official site and description).
- Right side: an arrow indicator.
- Behavior: clicking anywhere on the whole bar opens the CatsCo official website in a new tab.

## Boundaries
- Applies only to the CatsCo website footer bar described in the supporting evidence. Do not extend it to other page elements, other sites, or other footer styles.
- Do not apply this pattern while the user is correcting or iterating on the task.
- The evidence is limited to one completed exchange; do not claim details about the site beyond what the evidence states.
