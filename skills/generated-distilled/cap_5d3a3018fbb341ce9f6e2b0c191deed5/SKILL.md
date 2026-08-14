---
name: "explain-stock-listing-check-script"
description: "Explain the design of a temporary, read-only Python script that confirms a stock's listing status and ticker via Google News RSS and reads current quote fields (regularMarketPrice, time, exchange) from the Yahoo Finance chart API."
user-invocable: true
x-xiaoba-capability-handle: "cap_5d3a3018fbb341ce9f6e2b0c191deed5"
x-xiaoba-transition-id: "transition-b89ee7ad-7132-4bf4-ac42-2d331c3ba94d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#turn-4:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#episode-episode:4:84221542:settlement-2026-07-29T09:48:22.792Z"
---

# Explain Stock Listing Check Script Design

## When to use
Use when the user asks how a temporary, read-only Python script that checks a stock's listing status or current quote is designed — for example, "so it's script access? how is this script designed?" about a ticker lookup. This skill explains the design; it is not a general script-writing or trading workflow.

## What to explain
Describe the script as a **temporary, read-only Python lookup** with two steps:

1. **Confirm listing status and ticker** — use `requests` to read the Google News RSS feed; parse the headline titles to confirm whether the company is listed and to confirm the ticker code (in the observed episode, the ticker was SPCX).
2. **Read current quote fields** — call the Yahoo Finance chart API endpoint for the specific ticker; read the `regularMarketPrice`, timestamp, and exchange fields from the response.

## Scope and boundaries
- The script only reads **public web pages**. It does not log in to any account and does not operate on the user's computer (no local device control).
- Keep the explanation to this read-only design. Do not extend it to authenticated data access, local filesystem operations, automated trading, or any stateful action.
- Do not reuse this pattern while the user is correcting or iterating on the task.

## Verification limits
The observed episode records the design description but does not include the actual script source code, fetched RSS/API responses, or an independent check of the returned fields. Describe the design as stated, without claiming verified response contents or exact behavior beyond what was described.
