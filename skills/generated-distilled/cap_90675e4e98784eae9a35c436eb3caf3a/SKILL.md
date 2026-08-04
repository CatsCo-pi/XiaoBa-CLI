---
name: "implement-web-push-subscription-api"
description: "Implement and verify a Go Web Push service with authenticated subscription APIs, integration wiring, terminal-subscription cleanup, and explicit production-readiness boundaries."
user-invocable: true
x-xiaoba-capability-handle: "cap_90675e4e98784eae9a35c436eb3caf3a"
x-xiaoba-transition-id: "transition-379e527a-4e6d-4348-9de1-cad83885c8a8"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1050.jsonl#episode-episode:6:650cf9c7:settlement-2026-07-28T05:04:40.181Z"
---

# Implement Web Push Subscription API

Use this skill when a new task asks to add a Web Push service and subscription API to an existing Go server.

## Guidance

1. Inspect the current server integration points before editing, including route registration and any notification hub or dispatcher that must invoke push delivery.
2. Implement narrowly scoped Web Push support covering configuration and status reporting, authenticated subscription creation and deletion, strict subscription validation, privacy-preserving notification payloads, delivery, and removal of subscriptions after terminal `404` or `410` push-service responses.
3. Add focused server tests for the implemented behavior and run the relevant Go tests and `go vet` for the server package. Treat summarized prior test claims as context only; verify the current workspace directly.
4. Verify that routes and the notification hub are actually wired. Do not describe the feature as complete when only the service module and its tests exist.
5. Report separately what was implemented, what was verified, and what remains before production use. In particular, identify missing VAPID configuration and HTTPS testing on a physical device.

## Boundaries

- Apply only to a new task that matches this Web Push service and subscription API capability. Do not use it while the user is correcting or iterating on the prior task.
- Do not assume permission to access deployment configuration or VAPID signing keys. Configure credentials or perform deployment work only with explicit current authorization and available key material; never expose plaintext secrets.
- Do not claim production readiness without current HTTPS physical-device validation.
- Do not preserve episode-specific commits, branches, file restrictions, test counts, or completion claims as reusable defaults.
