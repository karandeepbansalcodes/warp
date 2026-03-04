/* Agent Dashboard — vanilla JS client */

const API = "/api/v1";

// ── Helpers ──────────────────────────────────────────────────────────────────

async function api(method, path, body) {
  const opts = { method, headers: { "Content-Type": "application/json" } };
  if (body) opts.body = JSON.stringify(body);
  const res = await fetch(`${API}${path}`, opts);
  return res.json();
}

function el(id) {
  return document.getElementById(id);
}

function statusBadge(status) {
  return `<span class="status status-${status}">${status}</span>`;
}

function agentCard(agent) {
  return `
    <div class="card">
      <span class="label">Agent #${agent.id}</span>
      <div class="title">${agent.name} ${statusBadge(agent.status)}</div>
      <div class="label">${agent.agent_type}</div>
      <button class="run-btn" onclick="runAgent(${agent.id})">▶ Run</button>
    </div>`;
}

// ── Agents ───────────────────────────────────────────────────────────────────

async function createAgent(type, inputId) {
  const name = el(inputId).value.trim();
  if (!name) return;
  await api("POST", "/agents", { name, agent_type: type });
  el(inputId).value = "";
  await refreshAll();
}

async function runAgent(agentId) {
  await api("POST", `/agents/${agentId}/run`);
  await refreshAll();
}

// ── Tasks ────────────────────────────────────────────────────────────────────

async function createTask() {
  const agentId = parseInt(el("task-agent-id").value, 10);
  const title = el("task-title").value.trim();
  if (!agentId || !title) return;
  await api("POST", "/tasks", { agent_id: agentId, title });
  el("task-title").value = "";
  await refreshAll();
}

// ── Reviews ──────────────────────────────────────────────────────────────────

async function createReview() {
  const agentId = parseInt(el("review-agent-id").value, 10);
  const filePath = el("review-file-path").value.trim();
  if (!agentId || !filePath) return;
  await api("POST", "/reviews", { agent_id: agentId, file_path: filePath });
  el("review-file-path").value = "";
  await refreshAll();
}

// ── Evaluations ──────────────────────────────────────────────────────────────

async function createEvaluation() {
  const agentId = parseInt(el("eval-agent-id").value, 10);
  const projectName = el("eval-project").value.trim();
  const toolName = el("eval-tool").value.trim();
  const wentWell = el("eval-well").value.trim();
  const improvements = el("eval-improve").value.trim();
  const details = el("eval-details").value.trim();
  const rating = parseInt(el("eval-rating").value, 10);
  if (!agentId || !projectName || !toolName) return;
  await api("POST", "/evaluations", {
    agent_id: agentId,
    project_name: projectName,
    tool_name: toolName,
    went_well: wentWell,
    improvements,
    details,
    rating,
  });
  el("eval-well").value = "";
  el("eval-improve").value = "";
  el("eval-details").value = "";
  await refreshAll();
}

// ── Refresh ──────────────────────────────────────────────────────────────────

async function refreshAll() {
  // Agents
  const agents = await api("GET", "/agents");
  const devAgents = agents.filter((a) => a.agent_type === "DEVELOPMENT");
  const reviewAgents = agents.filter((a) => a.agent_type === "CODE_REVIEW");
  const evalAgents = agents.filter((a) => a.agent_type === "EVALUATOR");

  el("dev-agents").innerHTML = devAgents.map(agentCard).join("");
  el("review-agents").innerHTML = reviewAgents.map(agentCard).join("");
  el("eval-agents").innerHTML = evalAgents.map(agentCard).join("");

  // Tasks
  const tasks = await api("GET", "/tasks");
  el("tasks-list").innerHTML = tasks
    .map(
      (t) => `
    <div class="card">
      <span class="label">Task #${t.id} · Agent #${t.agent_id}</span>
      <div class="title">${t.title} ${statusBadge(t.status)}</div>
      ${t.result ? `<pre style="color:#8b949e;font-size:.8rem;margin-top:.3rem">${t.result}</pre>` : ""}
    </div>`
    )
    .join("");

  // Reviews
  const reviews = await api("GET", "/reviews");
  el("reviews-list").innerHTML = reviews
    .map(
      (r) => `
    <div class="card">
      <span class="label">Review #${r.id} · Agent #${r.agent_id}</span>
      <div class="title">${r.file_path} ${statusBadge(r.status)}</div>
      ${r.findings ? `<div style="color:#8b949e;font-size:.8rem;margin-top:.3rem">${r.findings}</div>` : ""}
    </div>`
    )
    .join("");

  // Evaluations
  const evals = await api("GET", "/evaluations");
  el("evaluations-list").innerHTML = evals
    .map(
      (e) => `
    <div class="card">
      <span class="label">Eval #${e.id} · ${e.tool_name} · ${e.project_name}</span>
      <div class="title">Rating: ${"★".repeat(e.rating)}${"☆".repeat(5 - e.rating)}</div>
      <div style="font-size:.8rem;color:#3fb950">✓ ${e.went_well || "—"}</div>
      <div style="font-size:.8rem;color:#f85149">✗ ${e.improvements || "—"}</div>
    </div>`
    )
    .join("");
}

// Initial load
refreshAll();
