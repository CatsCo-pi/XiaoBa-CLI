---
name: "assess-pwa-implementation-plan"
description: "Assess how a web application's PWA portion is currently implemented and produce a grounded assessment plus a phased implementation plan with a bounded online-first MVP scope."
user-invocable: true
x-xiaoba-capability-handle: "cap_ddf09ee5866f4197989b36afc25a5a5b"
x-xiaoba-transition-id: "transition-e98232c2-a04b-4986-8946-765118c220c3"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#turn-2:delivery:write_file:call-id-79e58cc636e6-1, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#turn-2:delivery:write_file:call-id-0deb2a9faec1-2, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#turn-2:delivery:send_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#episode-episode:2:2dd08f3f:settlement-2026-07-28T04:08:10.775Z"
---

# Assess PWA Status and Produce an Implementation Plan

## When to use
Use when a user asks to evaluate how the PWA portion of a web application is currently done and to think through how to implement it (e.g., "思量一下我们这个部分的PWA做得如何，思量如何implement"). This is an assessment-and-plan request, not an implementation request. Do not reuse this pattern while the user is correcting or iterating on the same task.

## Approach

### 1. Ground the assessment in the actual repository state
- Identify the current worktree branch and its divergence from the upstream/main baseline (commits behind, changed files) before recommending anything.
- Run the baseline quality checks (test suite, build) to verify current health.
- Do not reuse episode-specific figures (e.g., "16 commits behind", "313 tests", "595.6 KB main JS", "194 KB CSS") as defaults — re-measure at execution time and cite only what you can verify. In the source episode these numbers were asserted inside the report but were not independently corroborated in the evidence.

### 2. Assess what exists vs. what is missing for PWA
- Typical foundations already present: responsive web app, HTTPS production entry, static asset caching, WebSocket reconnection.
- Typical missing pieces: Web App Manifest, Service Worker, install guidance, offline page, update prompt, Push, PWA automated acceptance. Confirm each against the actual codebase rather than assuming.

### 3. Define the MVP conclusion and scope
- Recommend an "installable, updatable, weak-network-aware, online-first" PWA.
- v1 scope: pre-cache only the versioned frontend shell; provide an offline fallback page; route API, WebSocket, uploads, and user media around the Service Worker cache (network-only).
- v1 explicitly defers: message offline caching, API response caching, attachment caching, Push, and background sending. Decide on those later based on real install, update, and weak-network metrics.

### 4. Produce a phased implementation plan
- First slice / first PR = "PWA shell": sync baseline; add PWA plugin + manifest (observed recommendation: vite-plugin-pwa with Workbox generateSW and a conservative caching strategy); generate icons; add offline page; implement update prompt, offline indicator, and recovery reconnect; configure Nginx; add tests.
- Keep the first slice reviewable and easily reversible; do not bundle Push, IndexedDB message caching, or background sending into it.
- Files commonly touched: webapp/package.json, vite.config.js, index.html, src/index.jsx, a few new components/styles, public/icons, offline.html, deploy/nginx/nginx.conf.
- Suggest reviewable commit slices (e.g., baseline sync; manifest/icons; SW/cache; status UI; Nginx; tests/docs).

### 5. Deliver the report
- Produce a conclusion-first assessment and implementation plan document (the observed delivery was a PDF such as "CatsCo PWA 现状评估与实施方案").
- The transferable capability is the grounded assessment and scoped plan; PDF/report rendering is only a delivery mechanism.

## Boundaries
- This skill covers assessment and planning only. Actual PWA implementation (manifest, Service Worker, caching code, Nginx changes) is follow-up work not covered by this evidence.
- Do not carry over the episode's access or permissions. The write/send operations targeted the developer's local machine; re-resolve paths and re-confirm authorization for the current target.
- Keep claims bounded to what the current repository state and run checks support; mark unverified figures as unverified rather than asserting them.
