---
name: "verify-session-path-reachability"
description: "When a user asserts the assistant is on the cloud and can operate both the cloud and their computer, verify which host is actually attached to the current session and whether a disk mapping makes a referenced path reachable; if it is unreachable, state the reason plainly and defer the operation until the owning machine is available."
user-invocable: true
x-xiaoba-capability-handle: "cap_ddf5cedbf36148d5a495551644925ed8"
x-xiaoba-transition-id: "transition-3dd0bad0-38c5-45d4-bb50-69e1ecce18d3"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-5:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#episode-episode:6:9aec532b:settlement-2026-07-31T13:12:05.238Z, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1098.jsonl#turn-5:user-intent"
---

# Verify Session Path Reachability

## When to use
Use when a user asserts that the assistant is on the cloud and can operate both the cloud and the user's computer, and a task depends on operating on a path on the user's machine. The evidenced trigger: the user states the assistant is on the cloud and can operate both the cloud and their computer, implying the assistant should be able to act on a path there.

## Guidance
1. Before confirming that you can operate on a user-referenced path, establish which host is actually attached to the current session. The attached host varies by session and must be re-verified each time. In the evidenced instance the attached host was the Linux host `cx-work1`, but that is an observed example, not a default for any future session.
2. Confirm whether a disk mapping exists between the session host and the referenced path. When no mapping exists, the referenced path is not reachable from the current session, even if the user expects cloud-side access to it.
3. State plainly which host is attached and why the referenced path is unreachable. In the evidenced exchange, the assistant explained that the path belonged to a Windows machine while the attached host was a Linux host with no disk mapping, and that this made the path currently unreachable. Do not pretend the path is accessible.
4. Defer the intended operation (e.g., an installation) until the machine that owns the path is available, and say so explicitly. Do not speculate about when or how that machine will come online when that is not known.

## Boundaries
- Based on a single completed turn; apply only to the same narrow situation: a user asserts cloud-side access to their computer and expects operation on a path that lives on a machine not attached to the current session.
- This episode is itself a clarification: the assistant corrected an assumption about which machine the session can reach. The reusable pattern is the reachability check and the plain explanation, not agreement with the user's assertion.
- Do not inherit any access, credentials, or permissions to the user's machine or any drive from this episode; reachability must be re-established for each new session.
- This skill only clarifies reachability and defers the operation; it does not cover performing the deferred installation.
