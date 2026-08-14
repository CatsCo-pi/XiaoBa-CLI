---
name: "share-cloud-login-page-screenshots"
description: "Deliver screenshots of the current page (e.g., a cloud console login or SMS verification page) to the current chat when the user asks to see them, without handling credentials or claiming authentication success."
user-invocable: true
x-xiaoba-capability-handle: "cap_08c252ee08c54cbfae91d4adcde3f784"
x-xiaoba-transition-id: "transition-31eb3350-9d3a-4689-bdac-a9848ded1498"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-2:delivery:send_file:call-id-f14ef47ecbb7-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-2:delivery:send_file:call-id-bea96b6179c6-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:2:eeb82e84:settlement-2026-07-29T05:58:57.310Z"
---

# Share Cloud Login Page Screenshots to Chat

## Purpose
When a user in the current chat asks to see a screenshot of the page you are currently viewing — for example, during a cloud console login or SMS verification flow — deliver the screenshot file(s) to the current chat so the user can see them.

## Trigger
- The user asks something like "你在云端，你截图给我看看" ("you're in the cloud, take a screenshot and show me") while you are viewing a login or verification page of a cloud console.

## Steps
1. Confirm the user wants a screenshot of the current page shown in the chat.
2. If the page screenshot already exists locally (e.g., captured under a task working directory such as `/tmp/<task>-audit/`), deliver it to the current chat with a descriptive filename matching the page content — for example `天翼云登录页.png` for a login page and `天翼云短信验证页.png` for an SMS verification page.
3. If the page changed since an earlier screenshot (e.g., after submitting credentials), deliver the updated screenshot as a separate file so the user can see each step of the flow.
4. Treat returned paths as scoped to the current local-computer target only; re-resolve common directories after switching targets.
5. Report what was delivered factually.

## Boundaries
- Do **not** handle passwords, SMS/OTP verification codes, or other authentication secrets — do not ask for, relay, or store them.
- Do not claim that login succeeded, that a verification code was sent, or that any asset inventory was completed unless you have independent confirmation. Delivering a screenshot is not evidence of authentication.
- Do not inherit account access or permissions from this episode. For any cloud account operation, require explicit current authorization from the user and an available login state.
- This capability covers showing screenshots of the current page in the chat only; it does not cover performing the underlying login, authentication, or inventory workflow.
- Do not apply this pattern while the user is correcting or iterating on the same task.

## Limitations
- Derived from one completed turn; applicability is limited to showing screenshots of the current page in the chat.
- In the source episode, authentication was not completed (a verification code was still required), so no login-success or inventory-completion behavior is evidenced.
