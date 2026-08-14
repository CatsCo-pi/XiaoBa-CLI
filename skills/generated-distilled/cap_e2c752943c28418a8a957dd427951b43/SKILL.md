---
name: "company-public-information-research"
description: "Research a named company using public information via currently available channels and produce a due-diligence briefing separating verified facts, inferences, and missing evidence."
user-invocable: true
x-xiaoba-capability-handle: "cap_e2c752943c28418a8a957dd427951b43"
x-xiaoba-transition-id: "transition-94528c7a-d55f-41ec-af4b-bcb9a101817b"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#turn-2:delivery:write_file:call-id-9a2055d00ba1-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#turn-2:delivery:write_file:call-id-732e697916f8-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#turn-2:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1037.jsonl#episode-episode:2:6e154bf6:settlement-2026-07-27T09:38:30.435Z"
---

# Named Company Public-Information Due-Diligence Briefing (公司公开信息尽职调查简报)

## When to use
Use when the user names a **specific company** and asks to investigate or learn about it using available (e.g., opencli) capabilities with public information — for example "你用各种opencli的能力看能不能了解一下高斯记忆/CatsCo这家公司". The task is to produce a public-information due-diligence briefing, not a generic write-up. This is not a general capability for researching arbitrary brands, people, articles, transcripts, or industries; it is scoped to a named-company public-information briefing with fixed analysis dimensions.

## Trigger
- The user names a specific company and asks to research / 了解 / 调查 it via available capabilities.
- The task is bounded to gathering publicly available information and summarizing it into a due-diligence-style briefing — not privileged, account-restricted, or internal data.

## Guidance
1. **Fix the input and scope before researching.** Identify the exact name(s) the user gave and treat same-name collisions as an unresolved identity question, not confirmation. (Illustrative: in the evidenced episode, "高斯记忆" search results were mostly unrelated 3D Gaussian memory research papers — that is an example of the ambiguity check, not a reusable finding about those companies.)
2. **Use only currently available public channels.** The evidenced turn drew on GitHub org/API, public repositories and releases, web/news search, Chinese media and job platforms, and the npm registry. Use only channels that are currently authorized and available. If a channel requires a login session that is not present (e.g., LinkedIn, Zhihu), do not fabricate access — record that verification gap as missing evidence.
3. **Structure the briefing with fixed analysis dimensions: verified facts, inferences, and missing evidence**, with explicit fact/opinion separation and citations confined to what was actually retrieved. The specific episode conclusions (CatsCo's product and multi-person open-source activity verifiable; "高斯记忆" as legal entity, website, funding, HQ, recruitment unverified) are illustrative examples of these categories only — never reusable conclusions about those companies.
4. **Re-derive all findings from live public sources at execution time.** Do not assert any episode-specific repository names, release counts, download numbers, URLs, metrics, or corporate identity claims. Record the observation date; treat all metrics as dated snapshots; note that download counts include update metadata/blockmap and do not equal unique users or business validation (paying customers, renewals, deployment scale).
5. **State limitations explicitly.** Absence of search results does not prove nonexistence; anything that could not be verified stays in the missing-evidence category.
6. **Deliverable.** Produce a structured briefing containing a conclusion summary, verified vs. missing evidence, a sources list, and the date. In the evidenced episode this was delivered as a Chinese-language PDF via send_file; that is one observed execution-time delivery format and may vary by environment — it is not a mandatory contract.

## Boundaries
- Applies only to named-company public-information due-diligence briefings using currently available public channels. Do not reuse the pattern while the user is correcting or iterating on the task.
- Do not inherit any access, credentials, or login sessions from the episode. Require explicit current authorization and an available login state for any account-gated channel; otherwise record the gap as missing evidence rather than asserting verification.
- Do not hard-code episode-specific findings (repository names, release counts, download numbers, URLs) or absolute file paths. Re-derive findings from live public sources and re-resolve working directories for the current target.
- Do not assert corporate identity (legal entity, official website, funding, HQ, recruitment) without public evidence; label such items as unverified when absent.

## Risks
- The capability is derived from a single completed episode and may not generalize.
- Findings are only as current and reliable as the live public sources at execution time.
- GitHub/download metrics are not business or user validation.
- Name collisions can mislead entity identification; unresolved identity must stay in missing evidence.
