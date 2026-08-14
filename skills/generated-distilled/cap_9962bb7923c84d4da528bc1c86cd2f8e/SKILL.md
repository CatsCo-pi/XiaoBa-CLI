---
name: "explain-graph-multihop"
description: "Explain what multi-hop means in graphs and Graph RAG: a hop is one edge traversal (A→B is 1 hop, A→B→C is 2 hops), multi-hop queries chain multiple relationships (e.g., 'my friend's colleague' is 2 hops), and Graph RAG uses multi-hop to connect entity relations and evidence."
user-invocable: true
x-xiaoba-capability-handle: "cap_9962bb7923c84d4da528bc1c86cd2f8e"
x-xiaoba-transition-id: "transition-a908be4e-1df1-4457-82cd-a02e34886960"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#turn-3:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-03/catscompany_cc_group_grp_1098.jsonl#episode-episode:3:cfc8ae91:settlement-2026-08-03T04:49:33.613Z"
---

# Explain Graph Multi-Hop

## When to use
Use this skill when the user asks what "multi-hop" (多跳) means in the context of graphs, graph queries, or Graph RAG — for example, a question phrased like "graph的多跳是什么".

## What to explain
- A "hop" in a graph means moving from one node to another along a single edge.
- Count hops by the number of edges traversed: A→B is 1 hop, A→B→C is 2 hops, A→B→C→D is 3 hops.
- A multi-hop query finds an answer by traversing multiple relationships in sequence. Example: "my friend's colleague" is a 2-hop query (friend relationship, then colleague relationship).
- In Graph RAG, multi-hop is used to connect multiple layers of entity relations and evidence.

## Boundaries
- This skill covers explaining the multi-hop concept as evidenced; it does not cover implementing multi-hop queries, building Graph RAG pipelines, or other graph operations.
- Apply it only when the user is asking for this explanation. Do not reuse it while the user is correcting or iterating on the task.
