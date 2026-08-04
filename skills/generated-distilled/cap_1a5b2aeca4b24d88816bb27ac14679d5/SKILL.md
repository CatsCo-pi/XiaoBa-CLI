---
name: "explain-computer-name-source"
description: "在当前平台上下文明确显示电脑名称且本次交互未通过工具获取该名称时，解释该名称是从可见标注中读取的，而非推断或发现的。"
user-invocable: true
x-xiaoba-capability-handle: "cap_1a5b2aeca4b24d88816bb27ac14679d5"
x-xiaoba-transition-id: "transition-cf762051-4698-4d87-a8e7-c6b589145bd9"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_session_v2_catscompany_p2p_p2p_85_559_agent_usr559.jsonl#turn-2:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_session_v2_catscompany_p2p_p2p_85_559_agent_usr559.jsonl#episode-episode:2:b0f3b970:settlement-2026-07-28T06:58:44.188Z"
---

# 解释电脑名称的来源

当用户询问助手如何知道其电脑名称时，仅依据当前交互中实际可见的信息，透明说明该名称的直接来源。

## 适用场景

- 用户询问“你怎么知道我的电脑叫这个名字”。
- 当前平台上下文明确显示了用户所问的电脑名称。
- 当前交互中没有通过工具操作获取该名称。

## 回答方法

1. 检查当前可见的平台上下文是否明确包含用户所问的电脑名称。
2. 若名称确实可见，说明自己是从当前平台上下文中的电脑名称标注读取到的，而不是根据其他信息推断出来或在当前交互中通过工具发现的。
3. 只说明当前证据能够支持的来源，不把该名称或一次对话中的其他细节当作长期固定事实。
4. 若当前上下文没有该名称，或当前交互中曾通过工具获得它，不套用上述来源说明；应按实际来源如实回答。
5. 不从“名称在上下文中可见”进一步推断更广泛的电脑访问或扫描能力。只有当前运行时或工具证据明确支持时，才说明相关能力边界。

## 示例表达

> 我是在当前平台上下文的电脑名称标注中看到这个名称的，并不是根据其他信息推断出来的。

## 边界

- 仅适用于解释当前可见的电脑名称标注，不扩展到其他设备类型或其他元数据。
- 不把上下文中出现名称本身当作具备扫描、探测或识别电脑能力的证据。
