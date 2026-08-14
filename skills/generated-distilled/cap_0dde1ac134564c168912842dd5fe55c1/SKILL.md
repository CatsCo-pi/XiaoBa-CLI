---
name: "fetch-official-website-icon"
description: "Fetch the original icon from a brand's official website, deliver it to the user, and update any related appearance spec with source, checksum, and usage rules."
user-invocable: true
x-xiaoba-capability-handle: "cap_0dde1ac134564c168912842dd5fe55c1"
x-xiaoba-transition-id: "transition-9263f44f-83de-4532-a1f6-9e845c13cd0a"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-23:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-23:delivery:send_file:call-id-ebd30a74a74f-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-23:delivery:send_file:call-id-53cbde079e24-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:24:2fa7eb13:settlement-2026-08-04T07:08:32.149Z"
---

# Fetch Official Website Icon

## Trigger
Use when a user asks to crawl / obtain the official website icon, e.g. 「官网图标你不会爬吗」("Can't you crawl the official website icon?"), expecting the original icon from the official site to be retrieved and delivered.

## Guidance
1. Confirm the brand/product and its official website from context (e.g., CatsCo). If the website is not identifiable, ask the user rather than guessing.
2. Retrieve the original icon (e.g., favicon / logo PNG) from the official website.
3. Deliver the icon file to the user with a clear, descriptive file name (e.g., via `send_file`).
4. If a related appearance/footer specification exists in the workspace, update it with the icon's source, checksum value (校验值), and usage rules, then deliver the updated spec alongside the icon.
5. Reply briefly confirming that the original icon was fetched and delivered, and that the spec was updated.

## Boundaries
- Applies only to fetching a public official website icon for a known brand/website. Do not extend to arbitrary site crawling, private or authenticated resources, or credential handling.
- Derived from a single completed episode; keep scope narrow and do not reuse while the user is correcting or iterating on the same task.
- Do not inherit any access or permissions beyond fetching a public icon from the official site.
