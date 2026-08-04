---
name: "browse-instagram-and-tiktok-briefly"
description: "Open Instagram and TikTok and briefly scroll each when explicitly requested, while stopping for manual login and reporting browser-state limitations accurately."
user-invocable: true
x-xiaoba-capability-handle: "cap_ac7225df48e5400b9e3d0886fe401970"
x-xiaoba-transition-id: "transition-45cef7ad-0145-45eb-a9dc-5e345aa6245d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1055.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1055.jsonl#episode-episode:1:d1190099:settlement-2026-07-28T05:16:49.718Z"
---

# Browse Instagram and TikTok Briefly

Use this skill when the user asks to open both Instagram and TikTok and browse or auto-scroll each for about 30 seconds.

## Procedure

1. Confirm that the user currently authorizes browsing both services. If using an account is required, also require an available, user-authorized login state.
2. Open Instagram and TikTok in the browser.
3. If either service shows a login prompt, pause on that service and ask the user to complete login manually. Do not request, receive, or enter passwords, verification codes, or other authentication secrets.
4. When the requested pages are accessible, scroll each service for approximately 30 seconds.
5. Report separately what was attempted on each service. Claim successful browsing, elapsed time, login state, or displayed content only when the available browser controls or observations confirm it. If the browser view cannot be inspected, state that limitation and do not present command completion as confirmation of page state.

## Boundaries

- Apply only to a new request that specifically matches brief browsing of both Instagram and TikTok.
- Do not assume that prior access, authorization, or login state remains valid.
- Do not continue past authentication barriers or operate an unauthorized account.
