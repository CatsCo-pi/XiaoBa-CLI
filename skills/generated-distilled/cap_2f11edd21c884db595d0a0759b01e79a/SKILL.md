---
name: "create-topic-encyclopedia-webpage"
description: "Create a self-contained single-page HTML encyclopedia webpage about a named cultural or creative topic (e.g., 酒狐), with a themed layout, sticky table of contents, and content framed as a creative cultural-imagery compilation; confirms only local file creation via write_file and reports only environment-provided output."
user-invocable: true
x-xiaoba-capability-handle: "cap_2f11edd21c884db595d0a0759b01e79a"
x-xiaoba-transition-id: "transition-56e33ba8-ce1a-40d0-9fbf-f0cb20322032"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#turn-4:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1261.jsonl#episode-episode:4:e5af41d1:settlement-2026-08-04T05:23:26.822Z"
---

# Create a Single-Page Topic Encyclopedia Webpage

## Purpose
When a user asks to publish a webpage whose content is the encyclopedia (百科) of a named cultural or creative subject (e.g., 酒狐), create a single-page, self-contained HTML encyclopedia page framed as a creative cultural-imagery compilation. The evidence confirms local HTML file creation via `write_file`; it does not confirm external publication, hosting, or rendering verification.

## When to use
- The user asks to publish a single-page encyclopedia-style webpage about a named cultural, literary, or creative concept or entity.
- The content is a creative/cultural compilation rather than a verified factual encyclopedia entry.

## When not to use
- While the user is correcting or iterating on the same task rather than issuing a fresh request.
- For generic report or document writing, multi-page sites, or pages with server-side behavior.
- For requests where content must be presented as verified factual encyclopedia entries, or for arbitrary websites, domains, or deployment tasks beyond local file creation.

## Input requirements
- A topic name. If the topic or its nature (real-world entity vs. creative/cultural concept) is unclear, confirm before writing.

## Steps

1. **Scope the content as a creative/cultural compilation.** Frame the page as 创作性文化意象整理 (creative cultural-imagery compilation), not verified folklore, and include a note that specific legends should be checked against verifiable local gazetteers (地方志), story collections, and research materials.

2. **Create a self-contained HTML file** with `write_file` at a topic-specific local path such as `/tmp/<topic>-encyclopedia/index.html`. Include:
   - `<!doctype html>`, `lang="zh-CN"`, `<meta charset="utf-8">`, a viewport meta, and a descriptive `<title>`.
   - Inline CSS with a themed palette declared via `:root` variables (e.g., ink, paper, wine, gold, line) and a serif font stack.
   - A hero header with the topic title, a short intro line, and a seal/badge accent.
   - A sticky table-of-contents sidebar plus main content cards in a responsive grid that collapses on narrow screens.

3. **Organize sections** appropriate to an encyclopedia-style entry, e.g., 起源 (origins), 形象 (imagery), 文化与叙事 (culture & narrative), 创作使用 (creative use), 延伸阅读 (further reading), each as a headed card.

4. **Apply responsible-content rules inside the page:** do not attribute unverified regional legends, ethnic customs, or historical figures to the subject; mark original settings as 二次创作 (secondary creation) so creative interpretation is clearly separated from verifiable material.

5. **Confirm delivery accurately.** After `write_file` reports success, confirm that the file was created and report only what the environment actually returns (e.g., the success message or a link/path the environment itself provides). Do not claim external publication, a specific artifact URL, or desktop/mobile rendering acceptance unless the environment itself reports them.

## Boundaries
- Derived from a single completed episode; keep the pattern narrow and do not overgeneralize to arbitrary topics, site types, or publication workflows.
- The evidence covers creating a local HTML file and confirming the write; it does not establish access to or control over artifact hosts, servers, or deployment infrastructure.
- Settlement is absence-of-contradiction only and is not independent confirmation of publication or acceptance.
