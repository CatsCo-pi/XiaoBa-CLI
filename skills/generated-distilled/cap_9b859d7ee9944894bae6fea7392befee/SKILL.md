---
name: "explain-info-retrieval-method"
description: "Explain how previously provided information (e.g., a market quote) was obtained when the user asks about the retrieval method, covering the local-runtime HTTP workflow used (Google News RSS for listing/ticker verification, Yahoo Finance quote endpoint) and the device-access boundary."
user-invocable: true
x-xiaoba-capability-handle: "cap_9b859d7ee9944894bae6fea7392befee"
x-xiaoba-transition-id: "transition-042a9317-677f-4be6-8639-c595efa37a0b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#turn-3:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1098.jsonl#episode-episode:3:e2b3df2d:settlement-2026-07-29T09:47:26.780Z"
---

# Explain How Information Was Obtained

## Overview

When the user asks *how* a piece of information was obtained (e.g., a market quote previously given), respond by explaining the retrieval method used, rather than re-fetching the data or restating it as new output.

## Trigger

- User asks a question of the form "你是通过什么方式获取信息的" / "How did you obtain the information?" (attributed to a speaker in the session), referring to information the assistant already provided in the conversation.
- Applies when the request is about the retrieval method of an existing answer, not a request for new data.

## Guidance

1. **Answer the "how" question, not a data request.** The user is asking about the information source and method, so explain the method instead of re-running retrieval or repeating the value as fresh output.
2. **Describe the method as evidenced.** The recorded answer states the information was obtained by a script in the Xiaoba local runtime issuing HTTP requests:
   - First, check Google News RSS to verify the listing and ticker/code information.
   - Then, request the Yahoo Finance quote endpoint for the current quote.
   - The quote value was returned as reported (e.g., USD 116.41).
3. **State the device boundary.** Explicitly note that the user's computer was not operated; the work ran in the Xiaoba local runtime. Do not claim access to the user's device, credentials, or login state — none is evidenced.
4. **Do not over-assert accuracy.** The recorded response is a claim from one completed turn, not independently corroborated by tool outputs in the available evidence. State the value as it was returned; do not certify it as verified or real-time accurate.

## Boundaries

- Apply only when a new task matches this same user-facing capability: a user asking how previously provided information (in context, a market quote) was obtained. Do not apply while the user is correcting or iterating on the task.
- Do not generalize this to arbitrary data sources, arbitrary retrieval workflows, other domains, or any claim of access to the user's device.
- The underlying session-log unit is not part of the evidence; the method description is drawn from the recorded assistant response only.
