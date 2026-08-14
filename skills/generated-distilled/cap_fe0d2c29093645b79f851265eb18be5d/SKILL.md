---
name: "verify-service-restart"
description: "Verify whether a user-claimed service restart actually took effect on the current runtime instance by re-checking process PID, start time, queue state, and recent error logs before reporting the outcome and plausible explanations."
user-invocable: true
x-xiaoba-capability-handle: "cap_fe0d2c29093645b79f851265eb18be5d"
x-xiaoba-transition-id: "transition-f43bc491-f0dc-443c-ad65-82f49d40305d"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#turn-1:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1170.jsonl#episode-episode:1:3501b1af:settlement-2026-08-03T05:19:05.505Z"
---

# Verify Service Restart Took Effect

## Trigger
A user claims they just restarted a service (e.g., "我刚才重启了呀" / "I just restarted it") while a service issue is still being investigated, and the task is to confirm whether the restart actually took effect on the current runtime instance.

## Guidance
1. Do not accept the restart claim at face value. Independently re-verify the current runtime state before concluding whether the service was restarted.
2. Check the process identity and age on the instance in question: confirm the current process PID and its start time. If the PID and start time are unchanged from before the claimed restart, the service process on this instance was not actually restarted.
3. Check operational indicators tied to the issue at hand (e.g., queue depth such as `retry_wait` count, and recent error log entries such as new 401 responses). If the queue state is unchanged and no new errors appear, the observed behavior does not reflect a fresh start.
4. Report the verified state plainly to the user with the concrete values observed (PID, start time, queue counts, error observations), and state clearly that the restart did not take effect on this runtime instance.
5. Present possible explanations only as plausible, unverified hypotheses — for example, the restart may have applied to another machine or another service instance, or the restart command may not have taken effect. Do not assert any one of them as the confirmed cause.

## Boundaries
- Applies only to read-only verification and reporting of a user-claimed restart on the current runtime instance. Never perform, re-issue, or otherwise act on the restart, and do not touch or modify other machines or service instances.
- This episode evidences verification and reporting of observed state only; do not extend it to restarting services, granting access, or other externally stateful actions.
- The specific PID, start time, queue count, and error type from the episode are illustrative observations, not reusable constants; re-measure the live state each time.
