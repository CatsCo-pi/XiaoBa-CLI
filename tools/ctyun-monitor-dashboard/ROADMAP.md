# CTYun Agent Fleet 看板路线与数据契约

更新时间：2026-08-06

本文档是菲律宾及其他 CTYun 服务器 Agent 看板的持续建设记录。它把“看得到服务器”逐步扩展为“看得到服务器上的 Agent、能安全拉活、能解释 Agent 一天做了什么”。

## 1. 产品目标

每台服务器视为一个运行单元，每个运行单元至少承载一个 Agent。看板需要同时回答五个问题：

1. 服务器现在是否健康，负载、内存、磁盘和数据新鲜度如何。
2. 服务器上的 Agent 是否存活，运行什么版本，最近一次心跳是什么时候。
3. Agent 挂掉时，能否通过受控、可审计的动作拉活，而不是开放任意远程 Shell。
4. Agent 的能力和当天活动情况如何，包括 Skills、对话、Session、Token 和缓存命中。
5. Agent 当天完成了什么，是否有可追溯的工作日志报告。

“负债”按上下文解释为“负载”。如果后续确实需要财务或资源成本字段，再单独增加成本域，不与运行健康混算。

## 2. 当前已确认基线

### 已有实现

- `tools/ctyun-monitor-dashboard/app.py` 是一个只读的服务器监控服务。
- 已支持官方 CTYun 监控优先，按配置回退到批准的 `guest_ssh` 或 `guest_local` 采集。
- 已有接口：`GET /api/health`、`GET /api/snapshot`、`POST /api/refresh`。
- 已有服务器指标：CPU、内存、1 分钟负载、文件系统、磁盘读写、采样时间、延迟、告警和有限趋势。
- 配置会拒绝密码、Token、授权头等秘密字段；浏览器/API 不返回云凭据或 SSH 秘密。
- 已有静态服务器状态 Artifact，展示 18 台服务器的快照；该快照中的官方监控覆盖和数据新鲜度必须视为时间点证据，不能代替当前实时验证。
- 既有公开入口和目标实例的历史部署记录在 CTYun runbook 中；再次上线或变更前必须重新做外部探测和主机侧验收。

### 尚未实现

- Agent 进程、Supervisor、心跳、版本和启动时间的采集。
- Agent 与服务器的稳定身份绑定，以及多 Agent/单服务器关系。
- 拉活或重启动作、动作授权、幂等、冷却时间、回滚和审计。
- Skills 数量、版本、启用状态和变更历史。
- 对话、Session、Token、缓存命中等当天活动统计。
- 工作日志归档、日报生成和异常摘要。
- 具备写权限的控制面；当前服务仍以只读为安全边界。

## 3. 目标信息架构

### 总览页

- 顶部：服务器总数、健康数、需关注数、Agent 存活数、数据陈旧数。
- 第一层筛选：区域、服务器、Agent、健康等级、数据源、版本、最近活动时间。
- 第二层排序：健康指数最低、心跳最旧、错误最多、Token 消耗最高、缓存命中最低。
- 每台服务器一张卡：服务器健康指数、Agent 数量、存活比例、最近心跳、最近告警、当天活动概览。

### 服务器详情页

- 基础资源：实例 ID、名称、区域、内外网地址、生命周期、数据源。
- 资源健康：CPU、内存、负载、文件系统、磁盘 I/O、网络可用性、采样新鲜度。
- Agent 列表：每个 Agent 的运行状态、版本、进程、Supervisor、最近心跳、错误计数。
- 操作区：只显示该实例授权范围内的动作；默认只读，重启需要二次确认并记录原因。

### Agent 详情页

- 运行信息：Agent ID、服务器 ID、版本、构建号、启动时间、最近心跳、运行时长、Supervisor、进程号。
- 能力信息：Skills 总数、启用数、失败/不可用数、最近变更、版本分布。
- 活动信息：今日对话数、Session 数、输入/输出/缓存 Token、缓存命中率、错误数、平均响应时间。
- 工作报告：按时间线查看当天事件、Session 摘要、产物、异常和未完成事项。

## 4. 统一数据模型

所有时间使用 UTC 存储，展示层按用户时区转换。所有状态都带 `observed_at` 或 `collected_at`，没有时间戳的数据不能标记为“正常”。

### Server

```json
{
  "server_id": "ecm-...",
  "name": "xiaobacli-opencli-chinese-fonts",
  "region_id": "200000002769",
  "private_ip": "10.0.0.5",
  "public_ip": "139.135.125.37",
  "lifecycle": "running",
  "health": {
    "score": 86,
    "level": "healthy",
    "confidence": "high",
    "observed_at": "2026-08-06T00:00:00Z"
  },
  "metrics": {},
  "agent_ids": [],
  "telemetry": {
    "source": "official_api|guest_local|guest_ssh|agent",
    "last_seen_at": "2026-08-06T00:00:00Z",
    "stale": false
  }
}
```

### AgentRuntime

```json
{
  "agent_id": "agent-...",
  "server_id": "ecm-...",
  "display_name": "worker-a",
  "status": "running|degraded|stopped|unknown",
  "version": "1.2.3",
  "build": "git-sha-or-release",
  "process": {"supervisor": "systemd|docker|pm2|unknown", "unit": "...", "pid": 1234},
  "started_at": "2026-08-06T00:00:00Z",
  "last_heartbeat_at": "2026-08-06T00:00:00Z",
  "heartbeat_age_seconds": 12,
  "health": {"score": 92, "level": "healthy", "confidence": "high"},
  "capabilities": {"skills_total": 12, "skills_enabled": 11, "skills_failed": 1},
  "today": {"conversations": 0, "sessions": 0, "tokens": {}, "cache": {} }
}
```

### ActivityDaily

统计必须由 Agent 自己的事件或经过授权的本地观测生成，不从页面访问量推断工作量。

- `day`：按产品定义的业务时区切日。
- `conversations_started`、`conversations_completed`。
- `sessions_started`、`sessions_completed`、`sessions_active`。
- `tokens_input`、`tokens_output`、`tokens_cached`、`tokens_total`。
- `cache_requests`、`cache_hits`、`cache_misses`、`cache_hit_rate`。
- `errors`、`timeouts`、`mean_latency_ms`、`p95_latency_ms`。
- `last_activity_at`、`source`、`confidence`。

缺少某个统计源时返回 `null` 和明确的 `unavailable_reason`，不能显示为 0。

### WorkLogDaily

日报不是把原始对话全部暴露到看板。默认保存结构化摘要：

- 完成的任务数量和任务类别。
- 主要产物及其引用 ID。
- 重要变更和部署动作。
- 失败、重试、阻塞和未完成任务。
- 资源使用摘要和异常峰值。
- 生成时间、数据覆盖区间、摘要来源和完整性状态。

原始日志按最小必要原则保留在 Agent 所属日志系统；看板只取允许展示的摘要和脱敏引用。

## 5. 健康指数设计

健康指数不是把“今天没有对话”判为故障。运行健康和业务活跃度分开显示。

### Server Health Score，0 到 100

- 资源压力 45 分：CPU 10、内存 10、根文件系统 10、负载 8、磁盘 I/O 7。
- 可达性与生命周期 25 分：实例运行态 10、探针成功 10、关键端口/服务可达 5。
- 数据新鲜度 20 分：最近采样 10、连续采样 5、来源可信度 5。
- Agent 承载情况 10 分：Agent 存活比例 6、心跳新鲜度 4。

建议等级：90-100 健康，70-89 需关注，1-69 异常，0 或无关键数据 未知。

### Agent Runtime Health Score，0 到 100

- 心跳与进程 40 分：心跳 20、进程/容器存在 10、Supervisor 状态 10。
- 错误与稳定性 25 分：错误率 10、超时率 5、重启次数 5、连续失败 5。
- 版本与配置 20 分：版本受支持 10、配置完整 5、Skills 加载成功 5。
- 观测完整性 15 分：指标新鲜度 10、事件上报完整性 5。

状态优先于分数：心跳超时或进程确认停止时不能因为其他指标正常而显示“健康”。`unknown` 表示没有足够证据，不等于停止。

## 6. Agent 心跳与观测协议

第一版优先支持本地 Agent 端点或本地 Unix socket，由服务器看板的采集器读取；不把 Agent 管理凭据交给浏览器。

建议最小端点：

- `GET /agent/health`：进程、版本、构建、启动时间、心跳、Supervisor。
- `GET /agent/capabilities`：Skills 数量和状态，不返回 Skill 秘密配置。
- `GET /agent/activity/today`：当天聚合计数，不返回原始内容。
- `GET /agent/report/today`：当天脱敏工作报告或报告引用。

每次响应必须包含 `agent_id`、`server_id`、`schema_version`、`observed_at`、`source`。Agent ID 与服务器 ID 不一致时标记为身份异常，不自动合并。

若 Agent 尚未提供端点，短期可用本地 Supervisor 状态和只读进程探针填充运行状态，但版本、Skill 和活动字段显示为未知，不伪造完整数据。

## 7. 拉活与重启设计

这是后续写操作，不能沿用当前只读 `/api/refresh` 的语义。第一版只允许“重启指定 Agent 服务”，不允许重启整台服务器、不允许任意 Shell、不允许修改安全组。

### 动作流程

1. 看板读取当前 Agent 状态和最近心跳。
2. 用户确认指定 `server_id`、`agent_id`、动作、原因和影响范围。
3. 服务端创建幂等 `action_id`，检查权限、冷却时间和最近动作。
4. 通过 Cloud Assistant 或已批准的本机 Supervisor 控制器执行 allowlist 动作。
5. 立即返回 `accepted`，异步等待 Agent 心跳恢复。
6. 在 60 秒、5 分钟两个窗口重新采集并判定 `recovered|failed|unknown`。
7. 记录操作者、前后状态、执行出口、耗时、结果和回滚/人工介入建议。

### 安全约束

- 默认关闭写操作开关；必须有专门的动作权限。
- 只允许固定动作名，例如 `restart_agent_service`。
- 必须有目标服务器和 Agent 的双重绑定，禁止只按公网 IP 操作。
- 同一 Agent 设置冷却时间和最大连续重启次数，防止重启风暴。
- 操作前后保存状态快照，动作失败不自动升级为服务器重启。
- 所有动作可审计、可追踪、可去重；浏览器永远拿不到云密钥、SSH 私钥或服务凭据。

## 8. 分阶段路线

### P0 需求与契约固化

本轮完成：本文件、字段命名、健康指数初稿、权限边界、验收标准和未决问题。

验收：开发者可仅凭本文件判断哪些字段已实现、哪些字段必须由 Agent 提供，以及哪些动作需要额外授权。

### P1 服务器健康总览

复用现有 `app.py` 的官方监控优先采集，补齐所有已授权服务器的实例清单、生命周期、采样新鲜度、健康指数和区域能力状态。

验收：每台实例都有明确的 `healthy|warning|error|unknown`，任何陈旧或采集失败都可解释；不把无数据显示为健康。

### P2 Agent 存活与版本

建立 Agent 注册表和本地心跳采集。首批只做运行态、版本、启动时间、Supervisor、最近心跳和错误摘要。

验收：一台服务器多 Agent 可独立展示；Agent 停止、心跳超时、版本未知三种情况能区分；身份漂移产生告警。

### P3 受控拉活

实现单 Agent、单动作的 allowlist 控制器。优先 Cloud Assistant；没有可验证控制器时保持只读，不通过猜测 SSH 密码或开放端口推进。

验收：动作有确认、有幂等 ID、有冷却、有前后快照、有恢复判定、有审计记录；失败不会隐式重启服务器。

### P4 Agent 画像与当天活动

接入 Agent 自报的 Skills、对话、Session、Token、缓存和延迟聚合。所有无法取证的字段使用 `null + unavailable_reason`。

验收：活动统计按日切分、可重算、可标注时区；Token 和缓存定义固定；不存在时不显示虚假的 0。

### P5 工作日志日报

把结构化事件聚合成当天报告，默认脱敏，支持按 Agent、服务器和日期查询，并保留生成状态和数据覆盖范围。

验收：报告能列出完成、失败、阻塞、产物和关键动作；原始对话不默认进入看板；报告可追溯到事件或产物引用。

### P6 运营化

增加告警规则、版本分布、批量只读操作、日报定时生成、保留策略、导出和变更审计查询。

验收：告警去重、通知抑制、权限分层和数据保留策略经过演练；所有写操作均有回滚路径。

## 9. 推荐 API 形态

保留现有只读接口，并增量添加：

- `GET /api/servers`：服务器列表与健康摘要。
- `GET /api/servers/{server_id}`：服务器详情和 Agent 列表。
- `GET /api/agents`：Agent 列表、过滤和排序。
- `GET /api/agents/{agent_id}`：运行态、画像和今日活动。
- `GET /api/agents/{agent_id}/report?day=YYYY-MM-DD`：当天工作报告。
- `GET /api/actions/{action_id}`：动作状态，只读查询。
- `POST /api/agents/{agent_id}/actions/restart`：后续受控写操作，默认关闭。

任何写接口都必须使用明确的请求体、幂等键和审计字段；不支持把命令字符串直接传给后端。

## 10. 当前阻塞与下一步

当前实际阻塞是目标 CTYun 实例的访客操作通道：控制台账号已验证登录，但历史 SSH 凭据已失败，云助手/远程登录入口尚未完成当前会话验证。因此不能宣称实时看板已重新部署，也不能开始 Agent 端点探测。

下一次具备授权通道后，按以下顺序继续：

1. 只读确认目标实例上的现有服务、Supervisor 和端口，不重启、不改密码。
2. 确认 Agent 进程/容器/服务名称与版本查询方式。
3. 先实现 P2 的只读心跳适配器和测试夹具。
4. 将服务器模型和 Agent 模型接入现有 `/api/snapshot`，保持旧前端兼容。
5. 通过独立授权再评估 P3 的拉活控制器。

## 11. 未决问题

- 每台服务器上 Agent 的正式身份字段是什么，是否允许一个服务器多个 Agent。
- Agent 由 systemd、Docker、PM2 还是其他 Supervisor 管理。
- Agent 是否已有健康、能力、活动和报告接口；若没有，事件落盘位置和格式是什么。
- Token、缓存命中和 Session 的权威统计源是什么。
- “当天”按哪个时区切分，报告保留多久。
- 拉活是否只允许人工确认，还是允许经过冷却与阈值判断的自动拉活。
- 看板使用现有公开入口、内网入口还是额外的认证网关。

在这些问题得到证据前，默认选择是：只读优先、每个 Agent 独立身份、人工确认重启、UTC 存储并可配置展示时区、原始对话不进看板、缺失数据显式未知。
