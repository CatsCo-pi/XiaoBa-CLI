---
name: "deliver-static-site-html"
description: "When a user asks for a public access link to a built site or, if the site is static, an HTML file, provide the public URL when one exists, or deliver the static HTML artifact directly to the chat via send_file."
user-invocable: true
x-xiaoba-capability-handle: "cap_709618c853aa4e34b891b97230ebc5fe"
x-xiaoba-transition-id: "transition-16405866-d15a-437d-b45e-6845f757c873"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1056.jsonl#turn-3:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1056.jsonl#episode-episode:4:bbfbefda:settlement-2026-07-29T05:39:30.537Z"
---

# Deliver Static Site HTML

## When to use
Use when the user asks for access to a built site by requesting either a publicly accessible link or, if the site is static, an HTML file (e.g., "你得给我公网访问的连接，或者给我html（如果是静态的话）").

## What to do
1. Determine whether a publicly accessible hosting URL for the site already exists.
   - If a public URL is available: provide that URL to the user.
   - If no public URL is available and the site is a static build: locate the built static HTML artifact and deliver it to the current chat via `send_file`, passing the artifact's `file_name` and the resolved `file_path`.
2. Report the delivery to the user, including the file name and path.

## Boundaries and cautions
- This guidance covers only delivering the static HTML artifact to the chat. It does not establish public hosting, and a chat file delivery must not be presented as a public URL.
- Do not claim browser compatibility, Chrome testing, or offline operation unless you hold independent runtime evidence for that claim. The observed evidence here establishes file delivery and episode settlement only.
- File paths returned by tools are scoped to the execution target (e.g., `agent_self` / developer local computer). Re-resolve common directories after switching targets, and do not reuse episode-specific paths (such as `/opt/xiaoba-cli/work/catsco-homepage/CatsCo-首页-离线预览.html`) as reusable defaults.
- Do not inherit the episode's local filesystem access or target privileges; verify the artifact path for the current task before sending.
