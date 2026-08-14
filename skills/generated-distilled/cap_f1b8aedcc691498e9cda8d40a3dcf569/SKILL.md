---
name: "publish-html-artifact"
description: "Publish a ready-built HTML directory as a versioned artifact with a latest pointer by running the environment's publish-html-directory script directly via execute_shell (no skill or subagent delegation), and report the version and latest URLs from its structured JSON output."
user-invocable: true
x-xiaoba-capability-handle: "cap_f1b8aedcc691498e9cda8d40a3dcf569"
x-xiaoba-transition-id: "transition-d05c52b9-c8b6-4609-8d21-ddb8d26e587d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-31:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-31:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:32:150fdc67:settlement-2026-07-31T15:19:04.420Z"
---

# publish-html-artifact

## Purpose
Formally release a ready-built HTML directory as a versioned artifact with a `latest` pointer by executing the environment's `publish-html-directory` script directly via `execute_shell`, then reporting the version and latest URLs from its structured JSON output.

## When to use
- The user explicitly instructs a formal release ("正式发布") of a directory they have already prepared and expects a structured result.
- A prepared, pre-built HTML directory exists in the current environment with a page element that can serve as a QA selector (e.g., a `canvas`).

## Guidance
1. Preserve the execution boundary shown in the evidence: run the publication directly via `execute_shell`; do not invoke other skills and do not start subagents to perform this operation. Reply concisely with the result rather than a verbose explanation.
2. Resolve the publish script and a Node runtime at execution time rather than carrying over absolute paths from past runs. In this environment the script lives under the `cloud-html-artifact` skill's scripts directory (`publish-html-directory.mjs`).
3. Run the script against the prepared directory with `set -euo pipefail`, starting from a clean output file, and pass the required arguments: `--id` (artifact id), `--title` (display title), `--expect-selector` (CSS selector used for QA, e.g. `canvas`), and `--out` (path for the JSON result).
4. Read the structured JSON result and report its key fields to the user: `ok`, `published`, `version`, `version_url`, `latest_url`, `provider`, `qa`, and `errors`.
5. Report the `version_url` and `latest_url` as the primary outcome.

## Boundaries
- Only run when the user explicitly requests the release of a directory they prepared in the current session; do not infer permission to publish arbitrary content.
- This skill covers the single-step formal release of an already-built directory. It does not cover building the site, authoring game/content, fixing failed QA, or operating the artifact server.
- Do not claim specific acceptance-check counts (e.g., "16 项验收") unless the current run's QA output actually reports them.
- Do not hard-code episode-specific values (artifact id, title, version, or the artifacts server URL) as defaults; derive them from the current run.
