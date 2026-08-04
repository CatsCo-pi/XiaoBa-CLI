---
name: "report-repository-clone-location"
description: "在用户询问仓库 clone 到哪里时，区分并报告 worker、基准仓库和相关 worktree，同时避免把历史路径当作已验证的当前状态。"
user-invocable: true
x-xiaoba-capability-handle: "cap_e32de2f6675a43ee8275b031835a1f01"
x-xiaoba-transition-id: "transition-e0a55154-99c3-4bec-8f99-aaf3d69cb165"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#turn-6:assistant-response, /opt/xiaoba-cli/logs/sessions/catscompany/2026-07-27/catscompany_cc_group_grp_1041.jsonl#episode-episode:6:816f6ad1:settlement-2026-07-27T10:49:07.685Z"
---

# 报告仓库克隆位置

当用户询问“clone 到哪里了”或要求定位某次仓库克隆时，直接说明已知的位置，并清楚区分：

1. 承载克隆的 worker 或主机；
2. 基准仓库路径；
3. 相关 worktree 路径及其用途。

对于本次记录，只能表述为当时回复中记载的信息：clone 位于 pi-dal 当时对应的 `ck-worker-a841`，基准仓库为 `/home/xiaoba/app/repos/cats-company`，视频预览 worktree 为 `/home/xiaoba/app/worktrees/cats-company-video-preview`。

不要把这些主机名和路径当作其他任务的默认位置，也不要声称它们当前仍然存在或可访问。现有证据仅表明该答复已交付且在结算前未收到反驳，并未通过命令输出或文件系统检查验证位置。若用户要求确认当前位置或访问内容，仅在具备当前明确授权及可用访问状态时检查；否则说明无法验证，并请用户提供当前环境或授权。
