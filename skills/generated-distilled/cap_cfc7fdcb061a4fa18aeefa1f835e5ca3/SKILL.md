---
name: "diagnose-xls-table-preview"
description: "诊断表格文件无法预览的原因：先区分 .xlsx 与旧版 .xls 二进制格式差异而不是对话框差异，并建议补充 .xls 解析支持或先转换为 .xlsx。"
user-invocable: true
x-xiaoba-capability-handle: "cap_cfc7fdcb061a4fa18aeefa1f835e5ca3"
x-xiaoba-transition-id: "transition-1822a2de-89e8-4edc-9f80-c4986d3a57ef"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-4:user-intent, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#episode-episode:4:d1a22c5a:settlement-2026-08-11T09:28:25.221Z"
---

# 诊断表格文件无法预览：.xls 与 .xlsx 格式差异

## 用途
当用户报告某个对话框（会话）中发送的表格文件无法预览，并怀疑是"对话框差异"导致时，先按**文件格式差异**来诊断，而不是按界面/会话差异来回答。

## 触发场景
- 用户询问"为什么别的对话框的 xsl 格式的表格预览不了"之类的问题（用户可能把扩展名写作 "xsl"）。
- 场景中同时存在：新发送的文件可以预览，而别处/旧文件无法预览。

## 核心判断与决策规则
1. **先区分文件格式，而不是对话框差异。**
2. 新格式 `.xlsx`（OOXML）当前可以预览。
3. 旧版二进制格式 `.xls` 被前端明确设为"仅下载"——当轮解释是：现有解析器不支持旧二进制格式。
4. 给出结论与可选出路：
   - 补充 `.xls` 解析支持；或
   - 先将 `.xls` 转换成 `.xlsx` 再预览。

## 边界（重要）
- 本技能仅来自**单轮对话**证据，未出现纠正或矛盾，但证据较薄，不要过度推广。
- "前端仅下载、解析器不支持 .xls" 是当轮回复中的解释，未被系统日志独立证实；回答时应作为解释性说明，而不是已核实的产品事实。
- 证据未显示后续是否真的补了 `.xls` 解析支持或执行了格式转换；**不要声称这些功能已经实现**。
- 用户原话写的是 "xsl"，助手按 ".xls"（旧二进制 Excel 格式）理解；该术语差异在证据中未确认，回答前最好与用户确认实际文件扩展名/格式。
- 不要将本证据推广到任意表格系统、任意解析器、任意预览组件或外部系统行为。

## 证据来源
- `/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-4:user-intent`
- `/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#turn-4:assistant-response`
- `/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-11/catscompany_cc_group_grp_1474.jsonl#episode-episode:4:d1a22c5a:settlement-2026-08-11T09:28:25.221Z`
