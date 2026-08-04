# Philippines web-entry runbook

Last current probe: 2026-07-29 UTC, from the XiaoBa runtime.

## Stable resource anchors

- Cloud: China Telecom Cloud / CTYun (天翼云)
- Region label: Philippines
- Region ID: `200000002769`
- Instance ID: `ecm-1bd6`
- Private IP: `10.0.0.5`
- Public IP: `139.135.125.37`
- Dedicated security group ID: `sg-9mjeevc0n2`
- Dedicated security group name recorded later: `web-entry-opencli`
- Shared security group ID: `sg-rg7mqqeic9`
- Dedicated IAM subaccount name: `catsco-cli`
- Dedicated IAM group name: `catsco-cli-provisioner`
- OpenCLI profile: `y3cn3gat`
- OpenCLI browser session: `ctyun-audit`

## Safety boundary

- Do not change `sg-rg7mqqeic9` without explicit authorization. It is shared by three Philippines instances according to prior investigation.
- Keep public-entry changes on `sg-9mjeevc0n2`.
- Do not output or search broadly for the `catsco-cli` AK/SK. A second key pair was reported as securely stored and verified, but this runbook intentionally contains no secret and no secret-storage path.
- Reconfirm IAM and key state before relying on it; historical success is not proof that credentials remain active.

## Endpoint outcome

Final service endpoint:

`http://139.135.125.37:19990`

Current verification from the XiaoBa runtime on 2026-07-29:

- Three consecutive HTTP requests returned `200`.
- Remote IP was `139.135.125.37`.
- Each response body was `9221` bytes.
- Each body SHA-256 was `e508a661ab1d8d9ac78300a721cc5e0ea1b93e4d946c166f82bc657d342dc98e`.
- Response included `Via: 1.1 Caddy` and `Cache-Control: no-store`.
- TCP `19990` was open.
- TCP `8443` was unreachable.

A prior completion report recorded an independent external-node result of `5/5` reachable. That test is historical evidence and was not repeated while creating this runbook.

## Why 19990, not 8443

The completed operation recorded that port `8443` was unavailable or disabled in the Philippines region and the public entry was moved to `19990`. Treat this as the case-specific operational conclusion. Before generalizing it to another account, instance, or region, verify the current official restriction or reproduce it with cloud-side evidence.

Earlier state included an ingress rule for TCP `8443` from `0.0.0.0/0` on the dedicated security group:

- rule ID: `sgrule-ovz9rwmybm`

That rule did not make the service reachable. Do not assume its current existence or remove it without a fresh read and explicit authorization.

## Quick checks

Run from an external network path:

`skills/manage-ctyun-cloud/scripts/probe-public-endpoint.sh 139.135.125.37 19990 http`

Expected current outcome:

- TCP open
- HTTP status `200`
- body size `9221` bytes
- stable body digest across repeated requests

For contrast only, a TCP probe of `8443` is expected to be unreachable based on current evidence. Do not make `8443` the acceptance criterion for this case unless the user explicitly changes the requirement.

## Management capability paths

1. Official OpenAPI is preferred for deterministic inventory and repeatable writes. Confirm exact operations at `https://www.ctyun.cn/document/api`.
2. OpenCLI can automate an already-authorized web-console session. Historical binary path:
   `/root/.local/share/mise/installs/node/22/bin/opencli`
3. Cloud Assistant can run guest commands without SSH login credentials when the instance agent and IAM permissions are available.
4. VNC and TeleCloudShell still require an operating-system password or private key.
5. The community `ctyun-cli` project is not an official CTYun CLI. Use it only as a supplement and validate operations against official documentation.

## Fresh-session checklist

1. Confirm the current execution host and whether the historical OpenCLI profile exists there.
2. Run the endpoint probe before opening the console.
3. If healthy, avoid unnecessary writes and report current verification.
4. If unhealthy, re-read instance, NIC/public IP, security-group attachment, and ingress rules.
5. Confirm the dedicated group before writing and preserve the shared group.
6. Obtain guest visibility through Cloud Assistant or approved SSH.
7. Check listener, bind address, host firewall, container mapping, reverse proxy, and application.
8. Apply only the smallest idempotent delta.
9. Re-read, probe from outside, and capture response status/digest.
10. Record created rule IDs and exact rollback; never record secrets.
