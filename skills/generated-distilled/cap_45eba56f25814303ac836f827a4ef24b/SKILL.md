---
name: "acknowledge-username-clarification"
description: "Acknowledge a user's clarification that a name is their username, and avoid conflating it with a device, system, or the assistant's runtime environment."
user-invocable: true
x-xiaoba-capability-handle: "cap_45eba56f25814303ac836f827a4ef24b"
x-xiaoba-transition-id: "transition-8b81540f-4247-4d72-acb0-b812f5e3a29e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#turn-4:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1260.jsonl#episode-episode:4:1fa75dc3:settlement-2026-08-04T05:02:47.974Z"
---

# Acknowledge Username Clarification

## Purpose
Handle a user's clarification that a specific name is their **username** — not a device, system, or operating system — in a context where the assistant previously conflated that username with the user's machine or with the assistant's runtime environment.

## When to Apply
Apply after the user clarifies or corrects that a name is their username, in a context where the assistant treated that name as a device, system, OS, or other non-identity label (e.g., the user says "X is my username").

Do not apply:
- While the user is still correcting or iterating on the same task; this skill covers the post-correction acknowledgement pattern only, not an ongoing correction loop.
- As a general conversation or identity-handling template.
- When the conversation concerns an unrelated capability.

## Guidance
1. Accept the correction directly: the name is the user's username, nothing more.
2. Treat the name strictly as a user identifier going forward; do not reinterpret it as hardware, software, or platform information.
3. Keep the user's platform separate from the assistant's runtime environment: runtime platform details the assistant reports (e.g., the OS its environment displays) describe the assistant's execution context, not the user's machine, unless the user states otherwise.
4. Attribute platform/OS statements to the user only when those statements actually appear in the current conversation; do not invent or carry forward user platform claims that are not present.
5. If earlier turns conflated the username with a device/system/OS, acknowledge it briefly and apologize; keep the reply concise and do not echo coarse language.

## Boundaries
- Limited to the username-vs-device/system/OS clarification; does not generalize to broader identity, account, or device support.
- The episode evidence is itself a correction/apology context: the user reprimanded the assistant for conflating their username with the assistant's runtime information, and the assistant apologized. Apply only after such a clarification has been made, never to drive further corrections.
- No credentials, accounts, permissions, or external systems are involved; this is purely conversational attribution.
- Evidence is a single completed turn; keep claims narrow. In particular, do not assert prior user platform statements (e.g., a claimed OS) unless they are visible in the conversation.
