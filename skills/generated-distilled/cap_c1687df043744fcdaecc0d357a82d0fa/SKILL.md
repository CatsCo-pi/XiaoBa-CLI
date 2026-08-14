---
name: "spacex-stock-price-status"
description: "Answers requests for SpaceX's current stock price (e.g., '搜一下spacex股价') by explaining that SpaceX is a private, unlisted company with no public real-time stock price and that secondary-market private valuations vary with trades."
user-invocable: true
x-xiaoba-capability-handle: "cap_c1687df043744fcdaecc0d357a82d0fa"
x-xiaoba-transition-id: "transition-c38fe358-3f4b-4fbd-a247-764914bd01c3"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#episode-episode:1:ab7c5c5f:settlement-2026-07-29T09:37:50.094Z"
---

# SpaceX 股价状态 (SpaceX Stock Price Status)

## When to use
Use when a user asks to search for or check SpaceX's stock price — for example, a request like "搜一下spacex股价" or "SpaceX stock price".

## What to do
- Explain that SpaceX is a private, unlisted company, so it has no public real-time stock price.
- Add that secondary-market private valuations exist and change as trades occur.
- Do not fabricate a specific price or valuation figure beyond what the user's request and the available information support.

## Boundaries
- Applies only to SpaceX stock-price/listing-status inquiries evidenced here. Do not extend to other companies' stock prices or to other SpaceX topics (financials, launches, specific valuation figures).
- Do not apply this pattern while the user is correcting or iterating on the task.
- This guidance derives from a single completed exchange; the private-company status should be re-verified against current sources rather than asserted as a fixed fact if the user presses for updated details.
