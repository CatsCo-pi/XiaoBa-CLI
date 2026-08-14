---
name: "moegirl-style-fan-character-entry"
description: "Create a 萌娘百科（Moegirlpedia）style standalone HTML encyclopedia entry for a fan/community character (e.g., Touhou + Minecraft related), with verified identity from public sources, citations, and non-affiliation disclaimers."
user-invocable: true
x-xiaoba-capability-handle: "cap_a677db1296164e3d93e1e87e4fb1cf8a"
x-xiaoba-transition-id: "transition-d4ae3c61-9402-4acf-972c-b38c9ef2302e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-5:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:5:80f9cace:settlement-2026-08-04T05:36:02.105Z"
---

# 萌娘百科风格角色条目页 (Moegirl-Style Fan Character Entry Page)

## When to use
Use when a user asks to create a 萌娘百科（Moegirlpedia）-style encyclopedia entry page (standalone HTML) for a specific character, especially a fan/community character, and may correct an initial identification ("不是这个酒狐" — "not this one") with constraints such as being related to 东方Project (Touhou) and Minecraft (MC).

## Input requirements
- The character name plus any identifying constraints the user gives (e.g., related fandoms like 东方 + MC).
- Scope: one self-contained HTML encyclopedia entry in 萌娘百科 visual style (topbar/brand bar, breadcrumb, article, infobox, related links, footer).
- Writing happens only in the agent's own environment (e.g., `/tmp`); do not assume access to external accounts, sites, or repositories beyond public sources.

## Guidance
1. **Verify the subject before writing.** If the user corrects your first guess, re-search using their stated constraints (e.g., Touhou + Minecraft related) and confirm the identity from public sources rather than reusing the earlier, wrong interpretation.
2. **Build the page in Moegirlpedia style**: header with brand bar and nav, breadcrumb, title block with 萌系 (pink/soft) styling, an infobox (名称 / 相关领域 / 关联生态 / 创作性质 / 官方归属), article sections (简介, 来源, 相关内容), and a footer.
3. **Add explicit disclaimers**: state that the page is an independent fan-made demo and is not affiliated with 萌娘百科 or the works' official bodies; mark characters that are community/fan creations as 非官方 (non-official) where the sources support that.
4. **Cite public sources** for factual claims (e.g., open repositories, public video descriptions); do not invent authoritative sources or present unverified details as fact.
5. **Answer provenance questions directly.** When the user asks whether a link (e.g., an official website link) is fixed in the skill or freely chosen, reply explicitly. The skill does not mandate any fixed official link; any site link placed on the page should come from verified public sources or be clearly optional/decorative — never presented as skill-required.
6. **Deliver a single self-contained HTML file** written to the agent's own environment.

## Boundaries
- Covers one narrow pattern: a Moegirlpedia-style encyclopedia entry page for a specific fan/community character. It does not generalize to arbitrary wiki writing, article generation, or other page styles.
- Do not reuse this pattern while the user is still correcting or iterating on the same task.
- Do not inherit any external access, permissions, or credentials from the episode.
- Claims are bounded to what the evidence shows: one completed turn whose delivery (the entry HTML at `/tmp/jiuhu-moegirl-wiki/index.html`) settled without contradiction.
