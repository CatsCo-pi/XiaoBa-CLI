---
name: "answer-assistant-runtime-location"
description: "Answer questions about the assistant’s execution location from available current runtime context; state the XiaoBa local-runtime versus EASON Windows-computer distinction only when that exact distinction is currently supported."
user-invocable: true
x-xiaoba-capability-handle: "cap_0f408f4593e3413faf410678fee11ad7"
x-xiaoba-transition-id: "transition-30d77920-fd72-42ca-95f6-e6d41251f257"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_session_v2_catscompany_p2p_p2p_85_559_agent_usr559.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_session_v2_catscompany_p2p_p2p_85_559_agent_usr559.jsonl#episode-episode:1:c120a3a7:settlement-2026-07-28T06:58:11.912Z"
---

# Answer Assistant Runtime Location

Use this skill when a user asks which server or machine the assistant is running on and current runtime context is available to support the answer.

## Guidance

- Answer directly and briefly in the user’s language.
- Report only the execution location supported by available current runtime context.
- When current context explicitly supports the recorded distinction, state that the assistant is running in the XiaoBa local runtime and not on the user’s EASON Windows computer.
- Do not treat the historical response or its settlement record as evidence of the assistant’s current runtime location.
- Treat the answer as an execution-location statement only. Do not imply access to the user’s EASON computer or knowledge of broader infrastructure.
- If current runtime context is unavailable or does not support a location, say that the location cannot be confirmed rather than inferring it.
