---
name: "analyze-deerflow-deep-search-implementation"
description: "Read-only analysis of DeerFlow's backend website deep-search implementation (graph/subagent/search/browser/tool/provider): trace call chains, key files, and dependencies, and judge which parts are core search capabilities versus the shared web tool layer (web_search, web_fetch, browser), which public deep-research skills sit above."
user-invocable: true
x-xiaoba-capability-handle: "cap_f79481a5964045118e8a0c7442dd0617"
x-xiaoba-transition-id: "transition-bad91266-c43b-48d1-9e26-fd4150ed7d5d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1279.jsonl#turn-4:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1279.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-04/catscompany_cc_group_grp_1279.jsonl#episode-episode:4:eef2acec:settlement-2026-08-04T10:50:42.172Z"
---

# Analyze DeerFlow Website Deep-Search Implementation

## Purpose
Perform a read-only analysis of DeerFlow's public website deep-search implementation in the backend, tracing the `graph` / `subagent` / `search` / `browser` / `tool` / `provider` code paths and producing a call chain, key-file list, dependency map, and a judgment of which parts are core search capabilities versus shared tooling.

## When to use
Use when asked to analyze DeerFlow's deep-search / website-search implementation in the backend source, especially when the goal is to identify core search capabilities and assess how website access could be isolated or removed. The task must be analysis-only; do not modify files.

## Required inputs
- Read access to the DeerFlow backend source tree containing the `graph`, `subagent`, `search`, `browser`, `tool`, and `provider` areas.
- Explicit confirmation (from the user or task statement) that the task is read-only and that no files should be modified.

## Analysis steps
1. Locate and read the relevant backend modules: `graph`, `subagent`, `search`, `browser`, `tool`, `provider`.
2. Trace the call chain from search entry points through subagents and tool providers to the browser/web tool layer.
3. Record key files with their paths and the dependency edges between them.
4. Classify each component as either core deep-search capability or shared tool-layer capability.
5. Apply the boundary rule: `web_search`, `web_fetch`, and `browser` belong to a shared, multi-vendor tool layer; deleting public skills such as `deep-research` or `github-deep-research` does not by itself disable website access.

## Output format
- Text call chain with file paths for each hop.
- Key-file list with evidence excerpts (path + snippet).
- Dependency map between the identified modules.
- Judgment of which components are core search capability versus shared tooling.
- Explicit statement that the analysis was read-only and no files were modified.

## Boundary rule for isolation conclusions
When the analysis concludes how website access could be isolated, report it in two layers and keep it as a proposal:
- **Skill level**: public skills such as `deep-research` and `github-deep-research`, including their documentation and example references.
- **Tool-group level**: shared tools `web_search`, `web_fetch`, `browser` (multi-vendor shared tool layer, not deep-research exclusive).
State that removing or disabling anything is a modification that requires separate, explicit authorization; this capability only performs analysis.

## Boundaries / do not
- Do not modify any files; this capability is read-only analysis.
- Do not inherit write, administrative, or tool-management permissions from the episode.
- Do not generalize to other codebases or other analysis topics.
- Do not present the proposed mitigation (skill deletion / tool disablement) as executed state.
- Do not hard-code skill or tool inventories; verify against the actual repository at execution time.
