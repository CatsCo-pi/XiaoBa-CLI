---
name: "send-prepared-png-to-chat"
description: "Deliver a previously prepared PNG file to the current chat when the conversation identifies the artifact."
user-invocable: true
x-xiaoba-capability-handle: "cap_e053ba7a705643bc82b9c81c7668b51c"
x-xiaoba-transition-id: "transition-db17860e-d6f1-40c5-999e-68c49d534cbf"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#turn-4:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1056.jsonl#episode-episode:4:8dcfd8a0:settlement-2026-07-28T07:51:14.325Z"
---

# Send a Prepared PNG to Chat

Use this skill when the current conversation identifies a specific, prepared PNG that should be delivered to the current chat.

1. Confirm the intended local file is available in the current execution target and is a PNG. Resolve its path for the current target; do not reuse an absolute path from another environment.
2. Use `send_file` to attach the existing PNG with a clear file name appropriate to the conversation.
3. Report that the file was sent.

A vague instruction to begin is not sufficient on its own; rely on the preceding conversation to identify the artifact. This skill covers delivery only, not generating or editing the image, validating visual quality, or proving that the recipient opened or approved the file.
