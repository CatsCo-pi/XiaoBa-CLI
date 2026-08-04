---
name: "review-code-changes-before-merge"
description: "在合并前自行审查当前代码改动，报告具体发现、实际验证结果、未覆盖范围及有证据边界的合并影响判断。"
user-invocable: true
x-xiaoba-capability-handle: "cap_fc96ede6701548f5aa0c3ee449275643"
x-xiaoba-transition-id: "transition-7f02c396-5dcb-4b85-afa7-d4f2a376c807"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#turn-1:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-28/catscompany_cc_group_grp_1041.jsonl#episode-episode:1:ec93b849:settlement-2026-07-28T03:17:09.008Z"
---

# Review Code Changes Before Merge

当用户要求你在合并前自行 review 当前代码改动时，执行一次有证据边界的代码审查，并清楚区分已发现的问题、已完成的验证和未验证范围。

## 工作方式

1. 检查当前改动及其直接相关代码，优先寻找会阻断合并的正确性、状态管理和回归风险。
2. 对会被复用且输入可能变化的前端组件，检查加载、失败等瞬态状态是否会在关键输入变化时重置。例如，附件 URL 变化后，旧的视频播放失败状态不应继续影响新附件的展示。
3. 运行当前环境中可用且与改动相关的测试和构建。只报告实际观察到的命令结果；不要依据先前报告复用测试数量或成功结论。
4. 无法执行某部分验证时，明确说明原因和未覆盖范围。例如，环境缺少 Go 时，应说明服务端测试本轮未复跑，而不是暗示服务端已验证。
5. 按以下顺序给出简洁审查结果：
   - 按严重程度列出的具体发现；
   - 已运行的测试或构建及其结果；
   - 未运行或无法确认的验证；
   - 基于现有证据的合并影响判断。

## 判断边界

- 只有在代码检查和验证结果足以支持时，才说明“未发现阻断合并的问题”。这表示在已审查范围内未发现阻断项，不等于证明改动完全安全。
- 对发现的问题，说明触发条件和用户可见后果。若把问题定为低风险或非阻断项，应给出代码层面的理由；证据不足时不要作该判断。
- 不把测试未产生反例、交付完成或事后没有收到纠正，视为审查结论已经被独立验证。
- 本技能仅适用于针对当前代码改动的自行审查请求，不扩展为合并、提交、CI 操作或对未检查系统作保证。
