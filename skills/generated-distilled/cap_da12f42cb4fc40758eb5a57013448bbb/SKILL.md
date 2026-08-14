---
name: "public-app-port-exposure-planning"
description: "Plan port exposure and public access for a deployed application: bind to one fixed port, open only the needed TCP port, check for conflicts before deployment, configure auth and TLS, and use a 443 reverse proxy with 80 redirects for public services."
user-invocable: true
x-xiaoba-capability-handle: "cap_da12f42cb4fc40758eb5a57013448bbb"
x-xiaoba-transition-id: "transition-1e4b1b35-6f43-4c3b-82eb-f171c11f00d6"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#turn-11:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1085.jsonl#episode-episode:11:bc6b4cbe:settlement-2026-07-29T11:26:03.477Z"
---

# Plan Public App Port Exposure

## When to Use
Use when a user is deploying an application that needs public internet access and asks how to handle ports — which ports to open, how to avoid port conflicts, or what the best-practice exposure setup is.

## Guidance
Advise a minimal-exposure posture rather than opening a broad port range:

1. **Bind the app to one fixed port** and open only that TCP port. In the observed case, the application was told to listen on a fixed port (19990) with only TCP 19990 exposed.
2. **Check for port conflicts before deployment.** Verify the chosen port is not already occupied before starting the service.
3. **Configure authentication and TLS** on the exposed service so the open port is not left unauthenticated or unencrypted.
4. **For formal public-facing services**, prefer a reverse proxy on 443, use 80 only for redirects, and keep all other ports closed. The general posture is "not opening the whole range" — expose only what the application needs.

## Boundaries
- This is advisory guidance from a single completed turn; adapt the concrete port number and topology to the user's actual application, environment, and infrastructure.
- The fixed port 19990 is the value from the observed case, not a universal default; recommend picking and locking a single fixed port for the specific app.
- Covers exposure planning only — do not imply any firewall, cloud, or host access beyond what the user has authorized for their own deployment.
