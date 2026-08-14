---
name: "explain-http-403-forbidden"
description: "Explains an observed HTTP 403 in a request pipeline: corrects the framing (a 403 not caught by fallback, not special 403 handling), defines Forbidden, lists possible causes, and states when the specific cause cannot be determined from the log."
user-invocable: true
x-xiaoba-capability-handle: "cap_a05e0f4a6778461ca1fa8e907ded2404"
x-xiaoba-transition-id: "transition-50bc6d74-04c0-4ac5-b0fc-b7b1370cdf4c"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1149.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-30/catscompany_cc_group_grp_1149.jsonl#episode-episode:2:c293ad95:settlement-2026-07-30T11:38:38.689Z"
---

# Explain HTTP 403 Forbidden in a Fallback Context

## When to use
Use when a user asks, in the context of an observed error in logs or a request pipeline, what an HTTP 403 means, or whether the observed 403 is "special handling" for 403 responses.

## Guidance
1. Correct the framing: an observed 403 is not "special handling of 403" — it is a 403 response that was not caught by the fallback path.
2. Define the status: 403 Forbidden means the server received and understood the request but refused to execute it.
3. Present common possible causes as possibilities, not as a confirmed diagnosis: account or key lacking permission, model not authorized, quota/risk controls, or proxy routing-policy interception.
4. If the log hides the upstream error body (or the specific cause is otherwise not evidenced), state explicitly that the specific reason cannot currently be determined.
5. Do not assert a particular cause (authorization, quota, risk control, proxy) as fact unless the upstream error body or other evidence establishes it.

## Boundaries
- Apply only to a task matching this evidenced capability: explaining an observed 403/fallback scenario in logs or a request pipeline. Do not extend to general HTTP status education, arbitrary error triage, or diagnosing entitlement/quota issues without further evidence.
- Do not reuse this pattern while the user is correcting or iterating on the same task.
- Do not inherit or assume account, key, or model access from this episode; the listed causes are illustrative possibilities only, and the specific cause was not determinable from the log.
