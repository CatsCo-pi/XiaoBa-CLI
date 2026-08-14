---
name: "diagnose-missing-generated-distilled-update"
description: "Answer why generated-distilled had no update for a given day by distinguishing 'pipeline did not run' from 'pipeline ran but curator reviewed zero candidates, so none passed review and were written to generated-distilled'; report current backlog and cumulative-failure counts as observed at the time, and state explicitly when per-item elimination reasons were not retained in logs."
user-invocable: true
x-xiaoba-capability-handle: "cap_6bb760f7e3c348c8b65a6a3e18fe33e7"
x-xiaoba-transition-id: "transition-831ddea0-f8c1-4aa5-be90-8a2ed81f0282"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#turn-4:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-31/catscompany_cc_group_grp_1170.jsonl#episode-episode:4:131cb5e4:settlement-2026-07-31T04:14:37.862Z"
---

# 诊断 generated-distilled 缺失更新

## 适用场景
当用户询问“昨天为啥没有 generated-distilled 更新”（或某一天 generated-distilled 缺失更新的同类问题）时使用。

## 核心判断规则
“没有更新”不等于“没运行”。一次典型诊断应区分两种情形：

1. **流水线是否在运行**：检查调度器是否正常启动、游标是否在推进。若两者都正常，说明流水线本身在运行。
2. **是否有成果通过审核**：检查 curator 的已审成果是否为 0。若已审成果为 0，则没有候选通过审核并被写入 generated-distilled，因此该日没有更新。

结论句式（基于本 episode 观测到的解释模式）：
> 不是“没运行”。当日调度器正常启动、游标也在推进，但 curator 的已审成果为 0，所以没有候选通过审核并写入 generated-distilled。

## 需要报告的内容
- 当前积压与失败状态（如续审积压数、累计审核失败次数）应报告为**当时观测到的实际值**，不得复用本 episode 中的历史数字（76 续审、64 次累计失败仅代表该次观测时刻）。
- 若日志未保留某日逐项淘汰原因，应如实说明：具体淘汰原因无法从日志恢复，不应猜测或编造。

## 边界与限制
- 仅适用于同一个用户可见能力（generated-distilled 缺失更新诊断）；当用户正在纠正或迭代该任务时，不要复用本模式。
- 本模式来自单次完成的交互，诊断结论可能不通用；对新的缺失更新事件，应基于**当时可用**的日志与流水线状态重新核对，而不是直接照搬旧结论。
- 不继承任何日志、文件系统或系统状态的访问权限；仅在获得当前明确授权与可用登录/访问状态时读取相关日志与指标。
- 不要将本模式扩展到其他流水线、其他工件或其他领域。
