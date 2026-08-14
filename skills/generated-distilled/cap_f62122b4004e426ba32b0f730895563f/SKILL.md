---
name: "explain-multihop"
description: "Explains the concept of multi-hop (多跳) data forwarding, including a two-hop proxy-chain example and its trade-offs."
user-invocable: true
x-xiaoba-capability-handle: "cap_f62122b4004e426ba32b0f730895563f"
x-xiaoba-transition-id: "transition-e559c711-5dee-44ba-81b7-62eee3072064"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#episode-episode:2:ef4b3aba:settlement-2026-08-03T04:47:29.507Z"
---

# Explain Multi-hop (多跳)

## When to use
Apply when the user asks a definitional question about what 多跳 ("multi-hop") is — for example, "多跳是什么" or "what is multi-hop" in the context of proxy chains or multi-node data forwarding. Do not apply while the user is correcting or iterating on the task.

## Guidance
Explain the concept as evidenced:

- Multi-hop means data does not travel directly from the source to the destination; instead it is forwarded through multiple intermediate nodes.
- Give the proxy-chain example: 你的电脑 → 香港代理 → 美国代理 → 网站 (computer → Hong Kong proxy → US proxy → website), which is a two-hop proxy chain.
- State the trade-offs: advantages are hiding the origin and bypassing network restrictions; disadvantages are higher latency and a less stable link.

## Boundaries
- Bounded to explaining the concept as supplied in the evidence. Do not extend to configuring proxies, troubleshooting network links, or other operational tasks.
- Do not add claims about security guarantees, specific tools, or behaviors beyond the supplied explanation.
- Keep the response scoped to the multi-hop concept only; do not generalize to other networking topics without further evidence.
