---
name: "ctyun-monitor-dashboard-page"
description: "Deliver or regenerate the Simplified Chinese, dark color-scheme landing page (index.html) of the ctyun-monitor-dashboard tool: a read-only dashboard comparing CTYUN server pressure with CatsCo XiaoBa service/process runtime, written to tools/ctyun-monitor-dashboard/static/index.html under /opt/xiaoba-cli on the agent's local computer."
user-invocable: true
x-xiaoba-capability-handle: "cap_8825ed748405497cb658c18dd5d5306d"
x-xiaoba-transition-id: "transition-88b192e3-e3a8-4921-865b-24639416150e"
x-xiaoba-evidence-refs: "/opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#turn-5:delivery:write_file, /opt/xiaoba-cli/logs/sessions/catscompany/2026-08-07/catscompany_cc_group_grp_1288.jsonl#episode-episode:10:f0d39f12:settlement-2026-08-07T19:19:06.454Z"
---

# ctyun-monitor-dashboard-page

## Purpose
Deliver or regenerate the landing page (`index.html`) of the `ctyun-monitor-dashboard` tool: a Simplified Chinese, dark color-scheme, read-only dashboard comparing CTYUN server pressure with CatsCo XiaoBa service and process runtime. This is the narrow capability evidenced by one completed delivery of this exact page.

## When to use
Use when a task matches this same user-facing capability, e.g. the user says "继续" (continue) to complete this dashboard page, or asks to (re)generate the 天翼云实例与小八运行看板 landing page at `tools/ctyun-monitor-dashboard/static/index.html`.

Do not use:
- While the user is correcting or iterating on the task.
- For arbitrary HTML pages, other dashboards, reports, recaps, or unrelated file writes. This skill does not generalize to other artifacts or directories.

## Target and path scoping
- Tool target: `agent_self` (开发者 local computer), working directory `/opt/xiaoba-cli`.
- Write target: `/opt/xiaoba-cli/tools/ctyun-monitor-dashboard/static/index.html` (shown as `tools/ctyun-monitor-dashboard/static/index.html`).
- Paths belong only to the target above. Re-resolve common directories after switching targets; do not assume `/opt/xiaoba-cli` exists for other targets.

## Deliverable structure
Write a UTF-8 HTML5 document (81 lines, ~3.2 KB) with:
- `<!doctype html>`, `<html lang="zh-CN">`, viewport meta, `<meta name="color-scheme" content="dark">`.
- Title `天翼云实例与小八运行看板`; link `./styles.css`; load `./app.js` with `defer`.
- Hero header: eyebrow `CTYUN · XIAOBA · READ ONLY`, h1 `实例与小八运行看板`, subtitle stating comparison order (server overall pressure first, then XiaoBa service calls and process resources, partitioned by object to avoid confusion), jump-links nav to `#fleet-section`, `#instances-section`, `#service-section`, `#process-section`, a connection status element (`#connection`, initial text 正在连接), and a refresh button (`#refresh`).
- `#summary` section (aria-label 实例概览).
- Fleet overview section (`#fleet-section`): eyebrow `FLEET OVERVIEW`, h2 `服务器资源总览`, copy "一行一台服务器" comparing CPU, memory, root disk and system load; muted `#updated` timestamp (等待首轮采样); live container `#fleet` with `aria-live="polite"`.
- Instance details section (`#instances-section`): eyebrow `SERVER DETAILS`, h2 `实例状态`, abnormal instances first with healthy instances collapsed by default; `#filters` status filter bar; live container `#instances`.
- XiaoBa service section (`#service-section`): eyebrow `APPLICATION SERVICE`, h2 `CatsCo XiaoBa 服务`, copy that it reflects only service performance (business calls, success rate, latency), not whole-server resources; live container `#service-runtime` (class `workload-grid`).
- XiaoBa process section (`#process-section`): eyebrow `PROCESS RESOURCE`, h2 `小八进程资源`, copy that it shows only the XiaoBa process's own CPU, memory and running state, not the server's; live container `#process-runtime` (class `workload-grid`).

Reference content (exact artifact written in the episode):

```html
<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="color-scheme" content="dark">
  <title>天翼云实例与小八运行看板</title>
  <link rel="stylesheet" href="./styles.css">
</head>
<body>
  <main class="shell">
    <header class="hero">
      <div class="hero-copy">
        <p class="eyebrow">CTYUN · XIAOBA · READ ONLY</p>
        <h1>实例与小八运行看板</h1>
        <p class="subtitle">先比较服务器整体压力，再查看 CatsCo XiaoBa 服务调用与小八进程资源。不同对象分区展示，避免混淆。</p>
        <nav class="jump-links" aria-label="页面导航">
          <a href="#fleet-section">资源总览</a>
          <a href="#instances-section">实例详情</a>
          <a href="#service-section">XiaoBa 服务</a>
          <a href="#process-section">小八进程</a>
        </nav>
      </div>
      <div class="actions">
        <span id="connection" class="connection" role="status">正在连接</span>
        <button id="refresh" type="button">立即刷新</button>
      </div>
    </header>

    <section id="summary" class="summary" aria-label="实例概览"></section>

    <section id="fleet-section" class="section-block">
      <header class="section-head">
        <div>
          <p class="eyebrow">FLEET OVERVIEW</p>
          <h2>服务器资源总览</h2>
          <p class="section-copy">一行一台服务器，横向比较 CPU、内存、根盘和系统负载。</p>
        </div>
        <p id="updated" class="muted">等待首轮采样</p>
      </header>
      <section id="fleet" class="fleet" aria-live="polite"></section>
    </section>

    <section id="instances-section" class="section-block">
      <header class="section-head">
        <div>
          <p class="eyebrow">SERVER DETAILS</p>
          <h2>实例状态</h2>
          <p class="section-copy">异常实例优先；健康实例默认折叠，实例增多时页面仍保持紧凑。</p>
        </div>
        <div id="filters" class="filters" aria-label="实例状态筛选"></div>
      </header>
      <section id="instances" class="instances" aria-live="polite"></section>
    </section>

    <section id="service-section" class="section-block workload-section">
      <header class="section-head">
        <div>
          <p class="eyebrow">APPLICATION SERVICE</p>
          <h2>CatsCo XiaoBa 服务</h2>
          <p class="section-copy">业务调用、成功率与延迟，只反映服务表现，不代表整台服务器资源。</p>
        </div>
      </header>
      <section id="service-runtime" class="workload-grid" aria-live="polite"></section>
    </section>

    <section id="process-section" class="section-block workload-section">
      <header class="section-head">
        <div>
          <p class="eyebrow">PROCESS RESOURCE</p>
          <h2>小八进程资源</h2>
          <p class="section-copy">仅表示 XiaoBa 进程自身的 CPU、内存与运行状态，不是所在服务器的状态。</p>
        </div>
      </header>
      <section id="process-runtime" class="workload-grid" aria-live="polite"></section>
    </section>
  </main>
  <script src="./app.js" defer></script>
</body>
</html>
```

## Verification
- Confirm the write succeeded (e.g. "成功覆盖文件: tools/ctyun-monitor-dashboard/static/index.html", 81 lines, 3277 bytes) before declaring completion.
- Keep claims bounded: only absence of contradiction during the episode is evidenced, not positive confirmation of functional runtime behavior in a browser.

## Boundaries
- Only apply when a new task matches the same user-facing capability evidenced here.
- Do not reuse the pattern while the user is correcting or iterating on the task.
- Do not copy lifecycle words (settled/episode/candidate) into any public routing name.
- Do not extend this evidence to other dashboards, static sites, or file-write tasks.
