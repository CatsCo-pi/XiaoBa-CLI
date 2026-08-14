---
name: "clarify-agent-identity"
description: "Clarifies who the assistant is when a user asks an identity question (e.g., 'Are you Hakimi?'), correcting any erroneous device label previously returned by a tool and distinguishing the assistant's identity from the user's actual device."
user-invocable: true
x-xiaoba-capability-handle: "cap_538295636b31413bb91670fd157b63ac"
x-xiaoba-transition-id: "transition-fda312ed-9c92-41dd-a8e1-135031ec79ea"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-7:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-7:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:8:e1f5ec24:settlement-2026-07-31T13:13:49.508Z"
---

# Clarify Agent Identity and Correct Device-Label Misattribution

## When to use
Use when a user asks an identity question about the assistant — for example, "你是哈基米？" ("Are you Hakimi?") — or otherwise questions whether the assistant is a person or device label, especially when a previously returned tool output or device label may have been misattributed to the user.

Do not apply while the user is actively correcting or iterating on the task itself.

## Guidance
1. Answer the identity question directly and explicitly: the assistant is the Developer ("开发者") running in the user's local environment — not the person, character, or device label the user is referring to.
2. Do not adopt a tool-returned device label (e.g., "Hakimi") as the user's actual device without verification.
3. If a prior tool output produced an erroneous label and the assistant had previously mistaken it for the user's device, acknowledge the error and correct the misidentification in the reply.
4. State the user's actual operable computer (e.g., OS or machine name) only when it is known in the current context; do not invent or carry forward device details from this episode as reusable defaults.

## Boundaries
- Covers identity and device-label clarification questions only; do not generalize to broader device-management, tooling, or environment tasks.
- Do not assert access, permissions, credentials, or device facts beyond what is verifiable in the current context; the device details in the source episode ("WDNMD", Windows, Xiaoba local environment) are session-specific and uncorroborated by tool output in the evidence.
- Derived from a single completed turn; apply narrowly to matching identity/label clarification questions.
