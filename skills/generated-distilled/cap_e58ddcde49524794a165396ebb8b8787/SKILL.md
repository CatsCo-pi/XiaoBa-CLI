---
name: "search-on-user-pushback"
description: "When the user explicitly presses for a search (e.g., \"你倒是搜啊\"), perform an actual search and report findings, explicitly correcting any prior wrong answer instead of defending it."
user-invocable: true
x-xiaoba-capability-handle: "cap_e58ddcde49524794a165396ebb8b8787"
x-xiaoba-transition-id: "transition-d939c8f2-8ca5-47f8-87fd-0d2c7e871f54"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#turn-2:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#episode-episode:2:60edd7c1:settlement-2026-07-29T09:39:43.903Z"
---

# Search on User Pushback

## When to use
Use this when the user explicitly presses you to perform a search — for example, "你倒是搜啊" ("go search already") — typically after they doubt an earlier answer. The trigger is an explicit demand for a search, not a generic request for more analysis.

## Guidance
1. Acknowledge the demand and actually run a search against currently available sources; do not re-assert the previous answer from memory or reasoning alone.
2. Report what the search returns, and when it contradicts an earlier statement, explicitly correct the earlier judgment (e.g., "刚才我判断错了" — I was wrong before).
3. Identify or cite the source for factual claims such as listing status, ticker, or price. Do not present uncorroborated figures as established facts.
4. Use only sources and data access available at execution time; do not assume privileges beyond what is currently authorized.

## Boundaries
- Applies only when the user explicitly requests or insists on a search. Do not extend it to unrelated task iterations, general corrections, or analyses the user did not ask to search.
- Do not reuse the episode's specific factual claims (e.g., SpaceX being listed under SPCX at USD 116.41) as defaults — that claim was uncorroborated in the source episode and must not be carried forward.
- The source episode's verification only establishes that the turn completed without a contradiction signal; it does not independently confirm the accuracy of the reported market data.
