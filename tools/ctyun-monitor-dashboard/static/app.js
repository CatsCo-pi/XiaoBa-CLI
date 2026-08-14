const summaryEl = document.querySelector('#summary');
const filtersEl = document.querySelector('#filters');
const instancesEl = document.querySelector('#instances');
const updatedEl = document.querySelector('#updated');
const connectionEl = document.querySelector('#connection');
const refreshButton = document.querySelector('#refresh');

let pollTimer;
let activeFilter = 'all';

const nf = new Intl.NumberFormat('zh-CN', { maximumFractionDigits: 1 });
const intf = new Intl.NumberFormat('zh-CN', { maximumFractionDigits: 0 });
const errorStatuses = new Set([
  'collector_error',
  'collector_unconfigured',
  'region_unsupported',
  'api_error',
  'no_recent_data',
]);

function text(tag, value, className) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  element.textContent = value;
  return element;
}

function bytes(value) {
  if (value === null || value === undefined || !Number.isFinite(Number(value))) return '待采样';
  const units = ['B', 'KB', 'MB', 'GB', 'TB'];
  let current = Number(value);
  let index = 0;
  while (current >= 1024 && index < units.length - 1) {
    current /= 1024;
    index += 1;
  }
  return `${nf.format(current)} ${units[index]}`;
}

function percent(value) {
  return value === null || value === undefined || !Number.isFinite(Number(value)) ? '待采样' : `${nf.format(value)}%`;
}

function duration(seconds) {
  if (seconds === null || seconds === undefined || !Number.isFinite(Number(seconds))) return '待采样';
  if (seconds < 60) return `${nf.format(seconds)} 秒`;
  if (seconds < 3600) return `${nf.format(seconds / 60)} 分钟`;
  return `${nf.format(seconds / 3600)} 小时`;
}

function ago(value) {
  if (!value) return '无采样';
  const timestamp = new Date(value).getTime();
  if (!Number.isFinite(timestamp)) return '时间未知';
  const seconds = Math.max(0, Math.round((Date.now() - timestamp) / 1000));
  if (seconds < 60) return `${seconds} 秒前`;
  if (seconds < 3600) return `${Math.floor(seconds / 60)} 分钟前`;
  if (seconds < 86400) return `${Math.floor(seconds / 3600)} 小时前`;
  return `${Math.floor(seconds / 86400)} 天前`;
}

function toneOf(instance) {
  if (errorStatuses.has(instance.status) || instance.health === 'unknown') return 'error';
  if (instance.health === 'warning' || instance.stale) return 'warning';
  return 'healthy';
}

function statusLabel(instance) {
  if (errorStatuses.has(instance.status) || instance.health === 'unknown') return '采集异常';
  if (instance.stale) return '数据陈旧';
  if (instance.health === 'warning') return '需关注';
  return '运行正常';
}

function runtimeTone(instance) {
  const service = instance.service;
  const agent = instance.agent;
  if (!service && !agent) return 'unknown';
  if (service?.status !== 'healthy' || service?.endpointOk === false || agent?.health !== 'healthy') return 'warning';
  return 'healthy';
}

function runtimeSummary(instance) {
  const tone = runtimeTone(instance);
  if (tone === 'unknown') return ['运行态待接入', 'unknown'];
  if (tone === 'warning') return ['服务需关注', 'warning'];
  return ['服务正常', 'healthy'];
}

function bar(value, label = '') {
  const numeric = Number(value);
  const safe = Number.isFinite(numeric) ? Math.min(100, Math.max(0, numeric)) : 0;
  const outer = document.createElement('div');
  outer.className = `bar ${safe >= 85 ? 'warn' : ''}`;
  outer.setAttribute('role', 'meter');
  outer.setAttribute('aria-valuemin', '0');
  outer.setAttribute('aria-valuemax', '100');
  outer.setAttribute('aria-valuenow', String(safe));
  if (label) outer.setAttribute('aria-label', label);
  const inner = document.createElement('span');
  inner.style.width = `${safe}%`;
  outer.append(inner);
  return outer;
}

function sparkline(series, max = 100) {
  const values = (series || []).filter(Number.isFinite);
  if (values.length < 2) return null;
  const ceiling = Math.max(max, ...values, 1);
  const points = values.map((value, index) => {
    const x = index * 100 / (values.length - 1);
    const y = 32 - Math.min(ceiling, Math.max(0, value)) * 32 / ceiling;
    return `${x},${y}`;
  }).join(' ');
  const trend = document.createElement('div');
  trend.className = 'trend';
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('viewBox', '0 0 100 32');
  svg.setAttribute('preserveAspectRatio', 'none');
  svg.setAttribute('aria-hidden', 'true');
  const line = document.createElementNS('http://www.w3.org/2000/svg', 'polyline');
  line.setAttribute('points', points);
  svg.append(line);
  trend.append(svg);
  return trend;
}

function summaryCard(value, label, tone = '') {
  const card = document.createElement('div');
  card.className = `summary-card ${tone}`.trim();
  card.append(text('strong', String(value ?? 0)), text('span', label));
  return card;
}

function renderSummary(summary = {}, instances = []) {
  const attention = instances.filter(instance => toneOf(instance) !== 'healthy').length;
  const running = instances.filter(instance => runtimeTone(instance) === 'healthy').length;
  summaryEl.replaceChildren(
    summaryCard(summary.total, '实例', ''),
    summaryCard(summary.healthy, '正常', 'good'),
    summaryCard(attention, '关注', attention ? 'warn' : ''),
    summaryCard(running, '服务', running ? 'good' : ''),
  );
}

function resourceCell(label, value, numeric, history, max = 100) {
  const cell = document.createElement('div');
  cell.className = 'resource-cell';
  cell.append(text('span', label, 'resource-label'), text('strong', value));
  if (Number.isFinite(Number(numeric))) cell.append(bar(numeric, `${label} ${value}`));
  else {
    const trend = sparkline(history, max);
    if (trend) cell.append(trend);
  }
  return cell;
}

function instanceResourceStrip(instance) {
  const strip = document.createElement('div');
  strip.className = 'resource-strip';
  const metrics = instance.metrics;
  if (!metrics) {
    strip.append(text('span', '暂无资源指标', 'resource-unavailable'));
    return strip;
  }
  const root = metrics.filesystems?.find(item => item.mount === '/');
  const history = instance.history || [];
  strip.append(
    resourceCell('CPU', percent(metrics.cpu_percent), metrics.cpu_percent),
    resourceCell('内存', percent(metrics.memory_used_percent), metrics.memory_used_percent),
    resourceCell('根盘', percent(root?.used_percent), root?.used_percent),
    resourceCell('负载', nf.format(metrics.load1), null, history.map(item => item.load1), Math.max(2, ...history.map(item => item.load1 || 0))),
  );
  return strip;
}

function statePill(label, tone = '') {
  return text('span', label, `state-pill ${tone}`.trim());
}

function instanceHeader(instance) {
  const head = document.createElement('div');
  head.className = 'instance-head';

  const identity = document.createElement('div');
  identity.className = 'identity';
  identity.append(text('span', '', 'status-dot'));
  const copy = document.createElement('div');
  copy.append(text('h3', instance.name || instance.id));
  const meta = document.createElement('div');
  meta.className = 'meta';
  [instance.region || '区域未知', instance.publicIp || '无公网 IP', instance.hostname || instance.id]
    .forEach(value => meta.append(text('span', value)));
  copy.append(meta);
  if (toneOf(instance) !== 'healthy') {
    const issue = instance.alerts?.[0] || (instance.metrics ? '数据新鲜度或运行状态需要确认' : '暂时无法获取资源指标');
    copy.append(text('p', issue, 'issue-brief'));
  }
  identity.append(copy);

  const state = document.createElement('div');
  state.className = 'state-line';
  const [runtimeLabel, runtimeClass] = runtimeSummary(instance);
  state.append(
    statePill(statusLabel(instance), toneOf(instance)),
    statePill(runtimeLabel, runtimeClass),
    text('span', `采样 ${ago(instance.observedAt)}`, 'sample-age'),
  );
  head.append(identity, instanceResourceStrip(instance), state);
  return head;
}

function sectionTitle(eyebrow, title, note) {
  const head = document.createElement('header');
  head.className = 'subsection-head';
  const copy = document.createElement('div');
  copy.append(text('p', eyebrow, 'eyebrow'), text('h4', title));
  if (note) copy.append(text('p', note, 'source-note'));
  head.append(copy);
  return head;
}

function compactMetric(label, value, tone = '') {
  const item = document.createElement('div');
  item.className = `compact-metric ${tone}`.trim();
  item.append(text('span', label), text('strong', value));
  return item;
}

function servicePanel(service) {
  const panel = document.createElement('section');
  panel.className = 'runtime-panel';
  if (!service) {
    panel.append(sectionTitle('APPLICATION SERVICE', '应用服务', '该实例尚未接入服务运行态采集'));
    panel.append(text('div', '运行状态未知，不等于服务停止。', 'empty compact'));
    return panel;
  }
  const calls = service.calls || null;
  const healthy = service.status === 'healthy' && service.endpointOk !== false;
  const note = service.source?.startsWith('cloud_assistant')
    ? `云助手只读采集 · ${ago(service.observedAt)}`
    : `最近 1 小时聚合 · ${ago(service.observedAt)}`;
  const head = sectionTitle('APPLICATION SERVICE', service.name || '应用服务', note);
  head.append(statePill(healthy ? '服务正常' : (service.collectionStatus === 'failed' ? '采集超时' : '需关注'), healthy ? 'healthy' : 'warning'));
  panel.append(head);
  const metrics = document.createElement('div');
  metrics.className = 'compact-grid';
  if (calls) {
    metrics.append(
      compactMetric('完成调用', intf.format(calls.completed || 0)),
      compactMetric('成功率', percent(calls.successRatePercent), calls.successRatePercent < 95 ? 'warning' : ''),
      compactMetric('平均延迟', calls.averageLatencyMs == null ? '待采样' : `${intf.format(calls.averageLatencyMs)} ms`),
      compactMetric('最终失败', intf.format(calls.failed || 0), calls.failed ? 'warning' : ''),
    );
  } else {
    metrics.append(
      compactMetric('服务状态', service.activeState || '未知'),
      compactMetric('子状态', service.subState || '未知'),
      compactMetric('健康端点', service.endpointStatusCode ? `HTTP ${service.endpointStatusCode}` : '未配置'),
      compactMetric('采集结果', service.collectionStatus === 'success' ? '成功' : (service.collectionStatus === 'failed' ? '超时' : '未知'), service.collectionStatus === 'success' ? '' : 'warning'),
    );
  }
  panel.append(metrics);
  return panel;
}

function processPanel(agent) {
  const panel = document.createElement('section');
  panel.className = 'runtime-panel';
  if (!agent) {
    panel.append(sectionTitle('PROCESS RESOURCE', '进程资源', '该实例尚未接入进程运行态采集'));
    panel.append(text('div', '进程状态未知，不等于进程停止。', 'empty compact'));
    return panel;
  }
  const healthy = agent.health === 'healthy';
  const title = agent.name && agent.name !== '应用进程' ? `${agent.name} 进程` : '应用进程';
  const note = `${agent.serviceUnit || '未发现服务单元'} · PID ${agent.mainPid || '待采样'} · ${ago(agent.observedAt)}`;
  const head = sectionTitle('PROCESS RESOURCE', title, note);
  head.append(statePill(healthy ? '进程正常' : (agent.collectionStatus === 'failed' ? '采集超时' : '需关注'), healthy ? 'healthy' : 'warning'));
  panel.append(head);
  const metrics = document.createElement('div');
  metrics.className = 'compact-grid';
  metrics.append(
    compactMetric('进程 CPU', percent(agent.cpuPercent)),
    compactMetric('进程内存', bytes(agent.memoryCurrentBytes)),
    compactMetric('整机占比', percent(agent.memorySharePercent)),
    compactMetric('运行时长', duration(agent.uptimeSeconds)),
  );
  panel.append(metrics);
  const recommendation = document.createElement('div');
  recommendation.className = `recommendation ${healthy ? 'ok' : 'warn'}`;
  recommendation.append(text('strong', agent.recommendation || '待判断'));
  (agent.recommendationReasons || []).slice(0, 2).forEach(reason => recommendation.append(text('span', reason)));
  panel.append(recommendation);
  return panel;
}

function filesystemPanel(instance) {
  const metrics = instance.metrics;
  const panel = document.createElement('section');
  panel.className = 'diagnostic-panel';
  panel.append(sectionTitle('RESOURCE DETAILS', '资源详情', '按需查看文件系统、磁盘 I/O 和采集来源'));
  if (!metrics) {
    panel.append(text('div', '暂无资源详情。', 'empty compact'));
    return panel;
  }
  const list = document.createElement('div');
  list.className = 'fs-list';
  (metrics.filesystems || []).forEach(filesystem => {
    const row = document.createElement('div');
    row.className = 'fs-row';
    row.append(
      text('strong', filesystem.mount),
      text('span', percent(filesystem.used_percent)),
      text('small', `${bytes(filesystem.used_bytes)} / ${bytes(filesystem.total_bytes)}，可用 ${bytes(filesystem.available_bytes)}`),
      bar(filesystem.used_percent, `${filesystem.mount} 使用率 ${percent(filesystem.used_percent)}`),
    );
    list.append(row);
  });
  if (!metrics.filesystems?.length) list.append(text('div', '暂无文件系统数据', 'empty compact'));
  const io = metrics.disk_io || {};
  const notes = document.createElement('div');
  notes.className = 'diagnostic-notes';
  notes.append(
    text('p', instance.alerts?.length ? instance.alerts.join('；') : '当前没有超过阈值的指标', instance.alerts?.length ? 'alert' : 'source-note'),
    text('p', `磁盘读取 ${bytes(io.read_bytes_per_second)}/s · 写入 ${bytes(io.write_bytes_per_second)}/s`, 'source-note'),
    text('p', `数据源：${instance.source === 'guest_ssh' || instance.source === 'guest_local' ? '实例内只读采集' : '官方云监控'} · 耗时 ${instance.latencyMs ?? '—'} ms`, 'source-note'),
  );
  panel.append(list, notes);
  return panel;
}

function futureActions() {
  const panel = document.createElement('section');
  panel.className = 'future-actions';
  panel.append(
    text('span', 'NEXT ACTION', 'eyebrow'),
    text('strong', '操作入口预留'),
    text('p', '后续可在这里放置受控拉活、刷新状态和操作记录；当前保持只读。', 'source-note'),
  );
  const button = text('button', '暂未开放', 'ghost-button');
  button.type = 'button';
  button.disabled = true;
  panel.append(button);
  return panel;
}

function renderInstance(instance) {
  const details = document.createElement('details');
  const tone = toneOf(instance);
  details.className = `instance ${tone}`;
  const summary = document.createElement('summary');
  summary.append(instanceHeader(instance));
  details.append(summary);

  if (!instance.metrics) {
    const message = instance.status === 'collector_unconfigured'
      ? '采集器尚未配置：等待批准的只读采集方式。'
      : ({
        region_unsupported: '该区域暂不支持官方云监控。',
        no_recent_data: '官方云监控暂无近期数据。',
        api_error: '官方 API 暂时异常。',
      }[instance.status] || '采集失败，下一轮会自动重试。');
    const errorBody = document.createElement('div');
    errorBody.className = 'instance-body unavailable-body';
    errorBody.append(text('p', message, 'error-copy'), futureActions());
    details.append(errorBody);
    return details;
  }

  const body = document.createElement('div');
  body.className = 'instance-body';
  const runtime = document.createElement('div');
  runtime.className = 'runtime-layout';
  runtime.append(servicePanel(instance.service), processPanel(instance.agent));
  const lower = document.createElement('div');
  lower.className = 'detail-layout';
  lower.append(filesystemPanel(instance), futureActions());
  body.append(runtime, lower);
  details.append(body);
  return details;
}

function sortInstances(instances) {
  const weight = { error: 0, warning: 1, healthy: 2 };
  return [...instances].sort((left, right) => {
    const toneDifference = weight[toneOf(left)] - weight[toneOf(right)];
    if (toneDifference) return toneDifference;
    return String(left.name || left.id).localeCompare(String(right.name || right.id), 'zh-CN');
  });
}

function matchesFilter(instance) {
  const tone = toneOf(instance);
  if (activeFilter === 'healthy') return tone === 'healthy';
  if (activeFilter === 'attention') return tone !== 'healthy';
  return true;
}

function renderFilters(instances) {
  const healthy = instances.filter(instance => toneOf(instance) === 'healthy').length;
  const attention = instances.length - healthy;
  const choices = [
    ['all', '全部', instances.length],
    ['attention', '需关注', attention],
    ['healthy', '正常', healthy],
  ];
  const buttons = choices.map(([value, label, count]) => {
    const button = text('button', `${label} ${count}`, `filter-button ${activeFilter === value ? 'active' : ''}`);
    button.type = 'button';
    button.setAttribute('aria-pressed', String(activeFilter === value));
    button.addEventListener('click', () => {
      activeFilter = value;
      renderInstanceList(instances);
    });
    return button;
  });
  filtersEl.replaceChildren(...buttons);
}

function renderInstanceList(instances) {
  renderFilters(instances);
  const visible = sortInstances(instances).filter(matchesFilter);
  if (!visible.length) {
    instancesEl.replaceChildren(text('div', '当前筛选条件下没有实例。', 'empty'));
    return;
  }
  instancesEl.replaceChildren(...visible.map(renderInstance));
}

function render(data) {
  const instances = Array.isArray(data.instances) ? data.instances.map(instance => ({
    ...instance,
    service: instance.service || (data.service?.instanceId === instance.id ? data.service : null),
    agent: instance.agent || (data.agent?.instanceId === instance.id ? data.agent : null),
  })) : [];
  renderSummary(data.summary || {}, instances);
  renderInstanceList(instances);
  updatedEl.textContent = `更新 ${ago(data.lastCycleAt)} · 每 ${data.pollIntervalSeconds || 15} 秒刷新`;
  connectionEl.textContent = '已连接';
  connectionEl.className = 'connection connected';
  clearTimeout(pollTimer);
  pollTimer = setTimeout(load, Math.max(5000, Number(data.pollIntervalSeconds || 15) * 1000));
}

function renderLoadError() {
  connectionEl.textContent = '连接失败';
  connectionEl.className = 'connection failed';
  instancesEl.replaceChildren(text('div', '暂时无法读取监控快照，正在重试。', 'empty'));
}

async function load() {
  try {
    const response = await fetch('./api/snapshot', { cache: 'no-store' });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    render(await response.json());
  } catch (error) {
    renderLoadError();
    clearTimeout(pollTimer);
    pollTimer = setTimeout(load, 5000);
  }
}

refreshButton.addEventListener('click', async () => {
  refreshButton.disabled = true;
  refreshButton.textContent = '刷新中';
  try {
    await fetch('./api/refresh', { method: 'POST' });
    setTimeout(load, 1200);
  } finally {
    setTimeout(() => {
      refreshButton.disabled = false;
      refreshButton.textContent = '立即刷新';
    }, 1400);
  }
});

load();
