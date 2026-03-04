# API Reference

Base URL: `/api/v1`

All request and response bodies use JSON. Dates are returned in ISO 8601 format.

---

## Health Check

### `GET /api/health`

Returns the service health status. Note: this endpoint is **not** under the `/api/v1` prefix.

**Response** `200 OK`

```json
{ "status": "ok" }
```

---

## Agents

### `GET /agents`

List all agents (all types).

**Response** `200 OK` — `AgentRead[]`

```json
[
  {
    "id": 1,
    "name": "builder-1",
    "agent_type": "DEVELOPMENT",
    "status": "IDLE",
    "created_at": "2026-03-04T12:00:00"
  }
]
```

### `POST /agents`

Create a new agent.

**Request body** — `AgentCreate`

| Field        | Type   | Required | Description                                         |
|--------------|--------|----------|-----------------------------------------------------|
| `name`       | string | yes      | Display name for the agent                          |
| `agent_type` | string | yes      | One of `DEVELOPMENT`, `CODE_REVIEW`, or `EVALUATOR` |

**Response** `201 Created` — `AgentRead`

### `GET /agents/{agent_id}`

Get a single agent by ID.

**Path parameters**

| Parameter  | Type | Description |
|------------|------|-------------|
| `agent_id` | int  | Agent ID    |

**Response** `200 OK` — `AgentRead`

**Errors** `404` — Agent not found

### `POST /agents/{agent_id}/run`

Trigger the agent's execution workflow. The behaviour depends on the agent type:

- **DEVELOPMENT** — processes all pending tasks, generates code snippets, marks tasks as done.
- **CODE_REVIEW** — reviews all pending reviews, reports pass/fail with findings.
- **EVALUATOR** — aggregates all evaluations into a summary report.

**Path parameters**

| Parameter  | Type | Description |
|------------|------|-------------|
| `agent_id` | int  | Agent ID    |

**Response** `200 OK` — `AgentRunResult`

```json
{
  "id": 1,
  "status": "COMPLETED",
  "message": "Completed 3 task(s)"
}
```

**Errors** `404` — Agent not found

---

## Tasks

Tasks are assigned to **Development** agents.

### `GET /tasks`

List all tasks.

**Response** `200 OK` — `TaskRead[]`

```json
[
  {
    "id": 1,
    "agent_id": 1,
    "title": "Implement login",
    "description": "",
    "status": "PENDING",
    "result": null,
    "created_at": "2026-03-04T12:00:00"
  }
]
```

### `POST /tasks`

Create a new task.

**Request body** — `TaskCreate`

| Field         | Type   | Required | Default | Description             |
|---------------|--------|----------|---------|-------------------------|
| `agent_id`    | int    | yes      |         | ID of the target agent  |
| `title`       | string | yes      |         | Task title              |
| `description` | string | no       | `""`    | Detailed description    |

**Response** `201 Created` — `TaskRead`

---

## Reviews

Reviews are assigned to **Code Review** agents.

### `GET /reviews`

List all reviews.

**Response** `200 OK` — `ReviewRead[]`

```json
[
  {
    "id": 1,
    "agent_id": 2,
    "file_path": "backend/app/main.py",
    "status": "PENDING",
    "findings": null,
    "created_at": "2026-03-04T12:00:00"
  }
]
```

### `POST /reviews`

Create a new code review.

**Request body** — `ReviewCreate`

| Field       | Type   | Required | Description                    |
|-------------|--------|----------|--------------------------------|
| `agent_id`  | int    | yes      | ID of the code review agent    |
| `file_path` | string | yes      | Path of the file to review     |

**Response** `201 Created` — `ReviewRead`

---

## Evaluations

Evaluations are assigned to **Evaluator** agents and capture developer-experience observations.

### `GET /evaluations`

List all evaluations.

**Response** `200 OK` — `EvaluationRead[]`

```json
[
  {
    "id": 1,
    "agent_id": 3,
    "project_name": "Agent Dashboard",
    "tool_name": "Warp",
    "went_well": "Fast code generation",
    "improvements": "Better error recovery",
    "details": "Detailed session notes...",
    "rating": 4,
    "created_at": "2026-03-04T12:00:00"
  }
]
```

### `POST /evaluations`

Record a new developer-experience evaluation.

**Request body** — `EvaluationCreate`

| Field          | Type   | Required | Default | Description                   |
|----------------|--------|----------|---------|-------------------------------|
| `agent_id`     | int    | yes      |         | ID of the evaluator agent     |
| `project_name` | string | yes      |         | Name of the evaluated project |
| `tool_name`    | string | yes      |         | Name of the tool evaluated    |
| `went_well`    | string | no       | `""`    | What went well                |
| `improvements` | string | no       | `""`    | What can be improved          |
| `details`      | string | no       | `""`    | Detailed notes                |
| `rating`       | int    | yes      |         | Rating from 1 to 5            |

**Response** `201 Created` — `EvaluationRead`

---

## Schemas Reference

### AgentRead

| Field        | Type     | Description                                         |
|--------------|----------|-----------------------------------------------------|
| `id`         | int      | Auto-generated ID                                   |
| `name`       | string   | Agent display name                                  |
| `agent_type` | string   | `DEVELOPMENT`, `CODE_REVIEW`, or `EVALUATOR`        |
| `status`     | string   | `IDLE`, `RUNNING`, `COMPLETED`, or `FAILED`         |
| `created_at` | datetime | Creation timestamp                                  |

### AgentRunResult

| Field     | Type   | Description            |
|-----------|--------|------------------------|
| `id`      | int    | Agent ID               |
| `status`  | string | Agent status after run |
| `message` | string | Summary of execution   |

### TaskRead

| Field         | Type          | Description           |
|---------------|---------------|-----------------------|
| `id`          | int           | Auto-generated ID     |
| `agent_id`    | int           | Owning agent ID       |
| `title`       | string        | Task title            |
| `description` | string        | Task description      |
| `status`      | string        | `PENDING`, `IN_PROGRESS`, or `DONE` |
| `result`      | string / null | Generated code output |
| `created_at`  | datetime      | Creation timestamp    |

### ReviewRead

| Field        | Type          | Description            |
|--------------|---------------|------------------------|
| `id`         | int           | Auto-generated ID      |
| `agent_id`   | int           | Owning agent ID        |
| `file_path`  | string        | Reviewed file path     |
| `status`     | string        | `PENDING`, `PASSED`, or `FAILED` |
| `findings`   | string / null | Review findings        |
| `created_at` | datetime      | Creation timestamp     |

### EvaluationRead

| Field          | Type     | Description                |
|----------------|----------|----------------------------|
| `id`           | int      | Auto-generated ID          |
| `agent_id`     | int      | Owning agent ID            |
| `project_name` | string   | Evaluated project          |
| `tool_name`    | string   | Evaluated tool             |
| `went_well`    | string   | Positives                  |
| `improvements` | string   | Areas for improvement      |
| `details`      | string   | Additional notes           |
| `rating`       | int      | Rating (1–5)               |
| `created_at`   | datetime | Creation timestamp         |
