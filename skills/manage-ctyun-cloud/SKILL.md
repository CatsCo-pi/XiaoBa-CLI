---
name: manage-ctyun-cloud
description: Safely operate and troubleshoot China Telecom Cloud (天翼云/CTYun) resources, especially ECS public-port exposure, security groups, Cloud Assistant access, IAM subaccounts, OpenAPI capability discovery, verification, and rollback. Use when asked to open or diagnose a CTYun port, locate a known CTYun instance or security group, obtain least-privilege management capability, or continue the Philippines web-entry case.
argument-hint: "<resource, endpoint, or management task>"
user-invocable: true
---

# Manage CTYun Cloud

Use this Skill for evidence-led CTYun operations. Complete the requested cloud task when authorized; do not stop at generic advice if safe tools and permissions are available.

## Non-negotiable safety rules

1. Never print, paste, log, commit, or send AK/SK values, passwords, private keys, session cookies, authorization headers, or signing intermediates.
2. Keep secrets out of command-line arguments. Load them only from an approved secret store or protected environment, and redact tool output.
3. Separate resource anchors from credentials. IDs, regions, public IPs, ports, and rule IDs may be recorded; secret values and secret storage paths must not be recorded unless the user explicitly needs a local retrieval pointer and disclosure is safe.
4. Use the least-privilege dedicated IAM identity. Do not silently broaden permissions to unrelated regions, products, instances, or security groups.
5. Treat shared security groups as high blast radius. Prefer a dedicated security group and never alter a known shared group unless the user explicitly authorizes that exact change.
6. Prefer read-only discovery first. Before a write, capture current state, identify the exact resource, define the intended delta and rollback, and make the write idempotent.
7. Re-read state after every write. Then verify from the workload host and from an independent external network path when possible.
8. Do not guess undocumented OpenAPI endpoints, request fields, signatures, region codes, or product capability. Confirm them from official CTYun documentation or observed console traffic.
9. Do not call the community project `ctyun-cli` an official CLI. It can supplement discovery, but the official CTYun documentation and OpenAPI are authoritative.
10. Potentially disruptive actions such as password reset, reboot, service restart, rule deletion, security-group replacement, public exposure expansion, or credential rotation require explicit authorization unless already unambiguously included in the current request.

## Fast start

1. Read `references/philippines-web-entry.md` when the task mentions `139.135.125.37`, `ecm-1bd6`, `sg-9mjeevc0n2`, port `19990`, port `8443`, or the Philippines web entry.
2. Run `scripts/probe-public-endpoint.sh HOST PORT [http|https|tcp]` for a current outside-in check. The script disables curl configuration and proxies, pins HTTP to the validated IP, and rejects non-public targets by default. Use `ALLOW_NON_PUBLIC_TARGET=1` only for an explicitly authorized private/loopback diagnostic. Save only non-secret evidence.
3. Classify the failure layer before changing anything:
   - DNS or outbound failure: resolution or egress path, including `EAI_AGAIN`.
   - Network timeout: security group, ACL, route, public IP binding, carrier restriction, or host firewall.
   - TCP refusal: path reaches the host but no listener accepts the port, or a reject rule is active.
   - TCP success but HTTP failure: reverse proxy, virtual host, TLS, application, authentication, or upstream issue.
4. Confirm the management path currently available. Do not assume a historical browser session or credential still works.
5. Read `references/openapi-coverage.md` for the API-first workflow, protected credential loading, allowlisted operations, region-ID rules, and the boundary between control-plane, monitoring, and guest state.
6. For a verified read-only API operation, use `scripts/ctyun_openapi.py`. It resolves the existing protected credential pointer by default, rejects unsafe credential-file permissions, signs only in memory, and prints a redacted summary unless an explicit protected output file is requested.
7. Read `references/instance-monitoring-dashboard.md` when the task involves instance CPU, memory, filesystem, load, disk I/O, monitoring Agent coverage, regional monitoring capability, or a monitoring dashboard.

## Related Skill routing

- If the user supplies a CTYun PDF or explicitly asks to read one, load `read-pdf` first and follow its intake pipeline before using extracted facts here.
- If the user requests a formal PDF audit, runbook, or change report, load `pdf-author-editor` and produce the PDF through that Skill's required manifest workflow.
- Use `manage-ctyun-cloud` for cloud discovery, authorization boundaries, changes, verification, and rollback. Do not delegate secret handling to an unrelated Skill.
- If a required Skill is unavailable, continue only with capabilities that are currently verified and state the limitation; do not invent a substitute capability.

## Resource discovery order

1. Start with user-provided anchors and `references/philippines-web-entry.md`.
2. Confirm current execution host before using local credentials, profiles, or browser sessions.
3. Prefer the official OpenAPI path first:
   - Read `references/openapi-coverage.md`.
   - Run an allowlisted read-only operation through `scripts/ctyun_openapi.py`.
   - Preserve the exact product region identifier; symbolic and numeric identifiers coexist and are not interchangeable without official evidence.
   - Enumerate every authorized product, region, project, and page when the user asks for all resources.
4. Treat API response layers separately: resource control-plane state, monitoring samples, and guest/application state are different evidence sources. OpenAPI cannot by itself prove process, listener, firewall, log, or application health.
5. For the known XiaoBa environment, browser automation remains a narrow fallback when an operation is not available or not yet verified through OpenAPI:
   - OpenCLI binary: `/root/.local/share/mise/installs/node/22/bin/opencli`
   - profile: `y3cn3gat`
   - browser session: `ctyun-audit`
6. Verify a browser session rather than assuming it:
   - `opencli --profile y3cn3gat browser ctyun-audit tab list`
   - Open the real console entry if no usable tab exists, then inspect state.
7. Use the CTYun official API catalogue at `https://www.ctyun.cn/document/api` to discover each exact operation and current request schema. Never derive a write endpoint from a read endpoint.
8. If only the web console exposes the needed operation, use it narrowly and capture the resulting resource ID and post-write state.

## Protected console credential retrieval

When CTYun browser login is required in this XiaoBa runtime, do not ask the user to resend the account or password before checking the approved protected store:

1. Read `/opt/xiaoba-cli/tmp/ctyun-credential-pointer` only inside a non-echoing helper and resolve the referenced OpenAPI credential file.
2. Require the pointer, referenced file, and sibling `ctyun-login.json` to be regular files owned by the current trusted runtime user with mode `0600`; reject symlinks, group/other access, missing files, unexpected JSON, or empty values.
3. Load only the exact `account` and `password` keys from the sibling JSON. Keep both values in process memory only. Never print them, return them in tool output, place them in command arguments or environment variables, write them into this Skill/repository, or persist them in browser automation logs, screenshots, recordings, or audit files.
4. Pass the values to the existing `y3cn3gat` / `ctyun-audit` browser session through a non-echoing in-memory input path. Accept the required user agreement only after confirming the page is the official `ctyun.cn` login origin.
5. Treat the credential file as a retrieval mechanism, not proof of a live session. Verify the resulting page state. If CTYun requests SMS verification, initiate the current request first and ask the user only for that new single-use code; never reuse a historical code.
6. If the protected file is absent, unsafe, malformed, or rejected by CTYun, report that exact blocker. Do not fall back to shell history, broad database dumps, plaintext copies, or repeated credential requests without first reporting the protected-store check.

## Capability acquisition

Choose the least powerful path that can complete the task:

1. Read-only OpenAPI access for inventory and state checks.
2. Dedicated IAM subaccount and group scoped to the required products, regions, and resources.
3. Cloud Assistant for commands inside an instance without SSH credentials, if the agent is available and IAM allows it.
4. SSH using an approved user and key when already provisioned.
5. VNC or TeleCloudShell only with an operating-system password or private key; they do not bypass guest authentication.
6. Password reset only after explicit authorization because it changes instance access state and may require a reboot or other impact.

When creating or retaining a dedicated automation identity:

- Use an unambiguous name such as `catsco-cli`.
- Prefer a dedicated group such as `catsco-cli-provisioner`.
- Grant only the permissions needed for the identified resources and operations.
- Create no more active access keys than needed.
- Store the secret once in an approved secret store; never display it in chat or audit notes.
- Verify identity with a harmless signed read-only request.
- Record only identity name, group, non-secret scope, verification time, and rotation/revocation procedure.

## Public-port workflow

### 1. Establish desired state

Record the exact instance, region, protocol, port, source CIDR, intended service, dedicated security group, and acceptance test. A request to “open a port” is not complete until the service is reachable and returns the expected protocol response.

### 2. Capture cloud-side state

Confirm:

- instance ID, private and public IPs, lifecycle state, and region;
- security groups actually attached to the instance or NIC;
- ingress rules and their IDs;
- whether the target group is dedicated or shared;
- VPC/NIC/public-IP binding and any network ACL or product restriction.

Known read-only global VPC endpoints observed in this environment:

- `GET https://ctvpc-global.ctapi.ctyun.cn/v4/vpc/describe-security-group-attribute`
- `GET https://ctvpc-global.ctapi.ctyun.cn/v4/vpc/describe-security-group-rules`

Do not infer a write endpoint from these names. Find the official documented create/delete operation before writing.

### 3. Capture guest-side state

Use Cloud Assistant or approved SSH to check:

- listener: `ss -lntp` or platform equivalent;
- bind address: prefer `0.0.0.0` or the intended interface, not only `127.0.0.1` for public service;
- host firewall: nftables, iptables, firewalld, or ufw;
- container publication: Docker/Podman port mapping and network mode;
- service and reverse-proxy status;
- local HTTP/TLS probe against loopback and private IP;
- application allowlists or authentication boundaries.

Run diagnostics before modifying. Restart only the affected component and only when authorized.

### 4. Apply the minimal delta

- Add or update only the required ingress rule on the dedicated security group.
- Use the narrowest source CIDR compatible with the requirement. `0.0.0.0/0` is acceptable only when public access is explicitly intended.
- Preserve unrelated rules.
- If a port is restricted by the region/provider, choose an approved replacement port and record the reason and final endpoint; do not keep retrying the restricted port.
- Make changes idempotent: detect an equivalent existing rule before creating another.

### 5. Verify end to end

Require all applicable checks:

- cloud-side rule exists after re-read;
- guest listener and firewall state match the intended port;
- TCP connection succeeds from outside;
- application protocol succeeds, for example HTTP `200` or expected TLS handshake;
- response content or digest is consistent across repeated probes;
- an independent external node check passes when available;
- unrelated shared resources were unchanged.

A browser-looking success page alone is insufficient if it was served by a cached proxy or a different IP. Record remote IP, status, timing, and a response digest when possible.

### 6. Rollback and audit

Create the audit record before the first write. Append observed state, authorization, each tool batch, each resource change, post-write re-read, and verification result as the work proceeds; do not reconstruct the record only from memory at the end. Use `references/audit-template.md` when no project-specific format exists.

Record:

- timestamp and actor identity name, never secret values;
- before/after rule state and created/deleted rule IDs;
- guest-side files or services changed;
- verification commands and summarized results;
- exact rollback: remove the created rule, restore the previous service/firewall state, and re-run probes.

## Diagnosis matrix

- `EAI_AGAIN`: investigate DNS/egress separately; it does not prove an ingress-port failure.
- TCP timeout with security-group rule present: inspect attachment, ACL/route/public-IP mapping, provider restriction, host firewall, and listener.
- TCP refusal: inspect listener, bind address, and explicit reject rules.
- Local HTTP works but public TCP times out: prioritize cloud path and host firewall.
- Public TCP works but HTTP fails: inspect reverse proxy, protocol mismatch, Host header, TLS, and upstream app.
- SSH port works but login is denied: network path is open; obtain an approved credential or Cloud Assistant capability rather than changing unrelated ingress.

## Reporting

Report verified facts, changes, and remaining risk. Clearly label historical evidence, current observations, and assumptions. Never claim an endpoint, IAM identity, access key, or external-node test was created or verified without current evidence.
