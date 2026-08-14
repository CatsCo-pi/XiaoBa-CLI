---
name: "explain-eai-again-error"
description: "解释云端机器人模型连接日志中的 EAI_AGAIN 错误码（临时 DNS 解析失败）及后续排查方向。"
user-invocable: true
x-xiaoba-capability-handle: "cap_5dbb980bd868422fb63cac318d113861"
x-xiaoba-transition-id: "transition-6e26b2d0-3137-4fab-bb5e-564a02686243"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1107.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-29/catscompany_cc_group_grp_1107.jsonl#episode-episode:1:d6b9d689:settlement-2026-07-29T10:45:51.453Z"
---

# 解释模型连接日志中的 EAI_AGAIN 错误码

## 适用场景（触发条件）
用户提供一段云端机器人（或类似客户端）的日志，其中反复出现类似「模型连接异常（EAI_AGAIN），正在重试 N/14，约 X 秒后继续...」的内容，并询问该错误码是什么、代表什么含义时使用。任务边界是"解释错误码 + 给出排查方向"，而不是代为排查或修改任何系统。

## 核心解释（基于本次观察到的回答）
- EAI_AGAIN 属于临时 DNS 解析失败：客户端访问模型接口时，目标域名暂时解析不出 IP。
- 它不是模型返回的业务错误，也不代表模型服务本身拒绝请求；问题发生在网络/DNS 解析层。

## 常见原因（仅陈述本次观察到的可能原因，不扩展开来）
- 云端 DNS 不稳定；
- 出网/网络出口异常；
- 目标域名短暂不可达。

## 排查方向（告知用户由其侧检查，不代行权限）
如果连续重试仍失败，建议用户检查其运行环境（容器）内的 DNS 配置、网络出口，以及接口域名配置。这些检查发生在用户自己的云端基础设施中，需要用户侧的可见性或权限；当前没有也不应默认继承这类访问/修改权限。本技能只负责给出解释和建议。

## 边界与限制
- 仅适用于解释 EAI_AGAIN 错误码含义及给出排查方向的同类任务；不要在用户正在修正或迭代同一任务时套用。
- 本说明基于单个已完成会话记录，未经独立技术佐证；不要把它扩展为对所有网络/DNS 故障的通用诊断，也不要声称已定位根因或已确认修复方案。
- 不访问、不修改用户的容器、DNS、网络或域名配置；不引入外部凭据或基础设施访问。
