# CTYun change audit template

## Request

- Requested outcome:
- Authorized scope:
- Acceptance test:
- Explicitly protected resources:

## Resource anchors

- Account or subaccount name:
- Region and region ID:
- Product and instance ID:
- Private and public IP:
- Dedicated security group name and ID:
- Shared security groups not to modify:
- Protocol, port, source CIDR:

Do not include AK/SK, passwords, cookies, authorization headers, private keys, or secret-store values.

## Before state

- Timestamp and observation source:
- Instance and network state:
- Attached security groups:
- Relevant ingress rules and IDs:
- Guest listener and bind address:
- Host firewall:
- Container mapping:
- Local application probe:
- Outside-in probe:

## Capability used

- Official OpenAPI, console, Cloud Assistant, or SSH:
- Dedicated identity name and non-secret permission scope:
- Identity verification method:
- Capability limitations:

## Change

- Exact minimal delta:
- Idempotency check:
- Created or changed resource IDs:
- Guest files or services changed:
- Unrelated resources confirmed unchanged:

## Verification

- Post-write cloud re-read:
- Guest-side verification:
- External TCP result:
- Application protocol result:
- Remote IP, response status, timing, bytes, and digest:
- Independent external-node result:

## Rollback

- Cloud rollback operation and target rule IDs:
- Guest rollback operation:
- Conditions that trigger rollback:
- Post-rollback probes:

## Remaining risk

- Unverified assumptions:
- Credential rotation or revocation follow-up:
- Monitoring and expiry follow-up:
