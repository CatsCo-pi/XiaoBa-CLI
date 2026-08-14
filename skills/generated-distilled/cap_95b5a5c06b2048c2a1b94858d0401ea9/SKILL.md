---
name: "add-provider-wire-compat-tests"
description: "Author focused characterization tests that lock an AI provider's current wire behavior (OpenAI chat-completions, OpenAI responses, Anthropic) for the XiaoBa-CLI provider abstraction, asserting exact request parameters and normalized response/tool-call/usage fields."
user-invocable: true
x-xiaoba-capability-handle: "cap_95b5a5c06b2048c2a1b94858d0401ea9"
x-xiaoba-transition-id: "transition-c45af9f7-96b1-4104-812d-4b2be3656825"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1379.jsonl#turn-1:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1379.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1379.jsonl#episode-episode:1:7116472d:settlement-2026-08-07T05:44:24.525Z"
---

# Add Provider Wire-Compatibility Characterization Tests

## When to use
Use when a task asks to add **focused characterization tests that lock an AI provider's current wire behavior** for the XiaoBa-CLI provider abstraction — specifically the OpenAI chat-completions, OpenAI responses, and Anthropic wire formats. The goal is to pin down today's actual request/response wire contract, not to change behavior.

Do **not** use this skill for arbitrary test suites, for changing provider behavior, or for other repositories/tasks without their own current authorization and evidence.

## What the evidence covers
This guidance is based on one completed episode that wrote a single test file:

- File: `tests/provider-wire-compatibility.test.ts` (node:test + `assert/strict`, axios-based captured requests/responses)
- Written under a restricted write scope for the executing principal; no credentials, tokens, or external permissions are inherited.

Only the **authoring of the test file** is evidenced. Declared deliverables (GitHub pull request, build/test evidence, compatibility findings summary) were part of the work bundle but their completion is **not** evidenced here — do not claim PR creation, CI runs, merges, or review outcomes.

## Steps
1. Confirm the task is to add characterization tests locking existing wire behavior for OpenAI chat-completions, OpenAI responses, and/or Anthropic through the provider abstraction (the loop profile is `provider-wire-compat@1` in repo `buildsense-ai/XiaoBa-CLI`).
2. Create a test file at `tests/provider-wire-compatibility.test.ts` in the task's working directory.
3. For each provider, capture the actual HTTP request/response (e.g., via axios) so tests assert the **exact wire parameters** and the **normalized provider output**.

## Assertions to include per provider (as shown in the evidence)
- Request-side:
  - `client.baseURL` matches the configured wire endpoint.
  - Request params: `model`, `system`, `messages`, `temperature`, `stream`, and `tools` — with tools normalized to `{ name, description, input_schema }` (e.g., `input_schema: lookupTool.parameters`).
  - Stream calls expose `onText` and `onComplete` callbacks; `stream: true` is asserted.
- Response-side (normalized result):
  - `result.content`, `result.stopReason` (e.g., `'tool_use'`), `result.toolCalls` shaped as `{ id, type: 'function', function: { name, arguments } }`.
  - `result.usage` with `promptTokens`, `completionTokens`, `totalTokens`.
  - `onComplete` receives the same value as the returned result.

## Boundaries
- Only apply when a new task matches this same user-facing capability; do not reuse the pattern while the user is correcting or iterating on the same task.
- Keep assertions tied to what the current wire behavior actually is at the time of writing; the evidence shows one snapshot and one test file, so do not overgeneralize to other providers, other repos, or unshown instruction details.
- Do not claim completion of un-evidenced deliverables (PR, CI, merge, findings summary) as part of this skill's output.
