---
name: "create-assistant-identity-cat-avatar"
description: "Create and deliver a cat avatar styled around the assistant’s own name or identity, with π/pi used only as a small accent."
user-invocable: true
x-xiaoba-capability-handle: "cap_905b58f4959b442d87525ea5346ff63b"
x-xiaoba-transition-id: "transition-2c4b4f31-a691-4759-821b-c82d99b17b32"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1027.jsonl#turn-4:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1027.jsonl#episode-episode:4:bf1dc00d:settlement-2026-07-27T08:13:44.232Z"
---

# Create an Assistant-Identity Cat Avatar with a Pi Accent

## When to use

Use this Skill when the user asks for an avatar styled around the assistant’s own name or identity, with:

- a cat as the main subject, and
- π/pi used only as a small accent rather than the dominant motif.

## Guidance

1. Preserve the requested visual hierarchy: make the cat the primary subject, use the assistant’s own name or identity to inform the style, and keep π/pi as a restrained decorative detail.
2. Generate the avatar as an image artifact.
3. Deliver the resulting image to the current chat with the available file-sending mechanism. Use the output path resolved for the current run rather than copying a path from prior evidence.
4. Treat local artifact paths as execution-target-specific. If the target changes, resolve the output location again before delivery.
5. Verify that file delivery completed. Do not treat successful delivery as independent proof that the image visually satisfies every requirement, because the available evidence confirms delivery but does not expose the image for content inspection.

## Boundaries

- Keep this workflow limited to an assistant-identity-styled cat avatar with π/pi as an accent.
- Do not generalize it to arbitrary specified names, avatar subjects, or mathematical branding.
- Do not reuse the evidenced filename, absolute path, or execution target as a default.
