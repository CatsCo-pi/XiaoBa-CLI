---
name: "query-sg-associated-vms"
description: "Query which VM instances are associated with a given Ctyun security group and report their names, IDs, private/public IPs via a temporary read-only extension of the Ctyun OpenAPI client."
user-invocable: true
x-xiaoba-capability-handle: "cap_66cb011f693b4299a8466d9cf7f8476a"
x-xiaoba-transition-id: "transition-1546611c-eaa6-4b02-bd1e-8c086138bfcf"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-17:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:18:cb8aefe6:settlement-2026-07-31T14:54:22.319Z"
---

# Query Security Group Associated VMs (Ctyun)

## When to use
Use when a user asks to check which VM instances are associated with a specific Ctyun (China Telecom Cloud) security group via the read-only VPC API endpoint `/v4/vpc/get-sg-associate-vms` and to report the associated instance IDs, private IPs, public IPs, and names. The user must supply a `regionID` and a `securityGroupID` for the current request.

## Input requirements
- A current, explicit user request that names the `regionID` and `securityGroupID` to query. Do not reuse episode-specific parameter values as defaults.
- A path to the Ctyun OpenAPI client script to copy (in the supporting episode this was `/opt/xiaoba-cli/skills/manage-ctyun-cloud/scripts/ctyun_openapi.py`).
- Explicit current authorization to run the read-only check and an available login state within the client. Never request, print, or handle plaintext credentials or verification codes.

## Procedure
1. Copy the client script to `/tmp` (e.g., `cp <client_path> /tmp/ctyun_assoc.py`) and restrict permissions on the copy.
2. Temporarily add the read-only GET endpoint definition to the `/tmp` copy only — never to an installed Skill. The episode inserted an entry with method `GET`, origin `https://ctvpc-global.ctapi.ctyun.cn`, path `/v4/vpc/get-sg-associate-vms`, and required parameters `regionID` and `securityGroupID`. Before writing, assert that the intended insertion anchor exists in the file.
3. Run the modified copy with the user-provided `regionID` and `securityGroupID`, writing the JSON output to `/tmp`.
4. Parse the JSON response (`returnObj`) and report only the associated instance names, IDs, private IPs, and public IPs. If the API returns no public IP for the associated VMs, state that explicitly instead of inventing data.
5. Do not modify installed Skills, consult documentation, start sub-agents, or perform any other operations. Never output credentials.

## If the command fails
Report the error summary as-is and stop; do not pivot to an alternative approach or retry with different operations.

## Boundaries
- Read-only: this capability only queries security-group membership; it does not change associations or perform any stateful action.
- Bounded input: applies to the security-group-associated-VMs query on the Ctyun client; do not generalize to arbitrary cloud APIs or reports.
- Episode-specific values (regionID `200000002769`, securityGroupID `sg-9mjeevc0n2`, and the two observed instance records) are examples from one completed check, not reusable defaults.
