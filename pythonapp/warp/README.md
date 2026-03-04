# Agent Dashboard

An enterprise-style Python application for managing AI coding agents. Features a **FastAPI** backend with async SQLAlchemy and a **vanilla HTML/CSS/JS** frontend dashboard.

## Overview

The Agent Dashboard lets you create and run three types of agents:

- **Development Agent** — generates code by processing assigned tasks.
- **Code Review Agent** — reviews files and reports findings (pass/fail with details).
- **DX Evaluator Agent** — collects developer-experience evaluations and produces aggregated summary reports.

Each agent follows a consistent lifecycle: create → assign work → run → view results.

## Prerequisites

- Python 3.12+
- [pip](https://pip.pypa.io/)
- (Optional) Docker & Docker Compose for containerised deployment

## Quickstart

```bash
# Install dependencies
make install

# Start the dev server (http://localhost:8000)
make dev
```

The frontend is served at the root (`/`) and the API is available under `/api/v1/`.

Interactive API docs are auto-generated at `/docs` (Swagger UI) and `/redoc`.

## Project Structure

```
backend/
  app/
    main.py          # FastAPI application factory & lifespan
    config.py         # Settings via pydantic-settings (env vars)
    database.py       # Async SQLAlchemy engine & session
    models/           # ORM models (Agent, Task, Review, Evaluation)
    schemas/          # Pydantic v2 request/response schemas
    services/         # Business logic (DevAgent, ReviewAgent, EvaluatorAgent)
    repositories/     # Data-access layer (repository pattern)
    routers/          # API route definitions
  tests/              # pytest + pytest-asyncio test suite
  pyproject.toml      # Tooling config (ruff, mypy, pytest)
  requirements.txt    # Python dependencies
frontend/
  index.html          # Single-page dashboard
  css/style.css       # Styles
  js/app.js           # Vanilla JS client
Makefile              # Development commands
```

## Architecture

The backend follows a **layered architecture**:

```
Router → Service → Repository → Database
```

- **Routers** define HTTP endpoints and validate input via Pydantic schemas.
- **Services** contain business logic and orchestrate repository calls.
- **Repositories** encapsulate all direct database queries.
- **Database** uses async SQLAlchemy with `aiosqlite` (local dev) or `asyncpg` (PostgreSQL).

## API

All endpoints are prefixed with `/api/v1`. See [docs/api.md](docs/api.md) for the full API reference.

| Resource      | List          | Create         | Extra                        |
|---------------|---------------|----------------|------------------------------|
| Agents        | `GET /agents` | `POST /agents` | `GET /agents/{id}`, `POST /agents/{id}/run` |
| Tasks         | `GET /tasks`  | `POST /tasks`  |                              |
| Reviews       | `GET /reviews`| `POST /reviews`|                              |
| Evaluations   | `GET /evaluations` | `POST /evaluations` |                     |

Health check: `GET /api/health`

## Development Commands

| Command       | Description                                |
|---------------|-------------------------------------------|
| `make install`| Install Python dependencies                |
| `make dev`    | Start dev server with auto-reload          |
| `make test`   | Run tests with coverage                    |
| `make lint`   | Run ruff + mypy checks                     |
| `make build`  | Build Docker images                        |
| `make down`   | Stop and remove containers                 |

## Configuration

Settings are loaded from environment variables with the `APP_` prefix:

| Variable              | Default                                      | Description          |
|-----------------------|----------------------------------------------|----------------------|
| `APP_APP_NAME`        | `Agent Dashboard`                            | Application title    |
| `APP_DATABASE_URL`    | `sqlite+aiosqlite:///./agent_dashboard.db`   | Database connection  |
| `APP_DEBUG`           | `true`                                       | Enable debug logging |

## Testing

```bash
make test
```

Tests use `pytest` + `pytest-asyncio` with an in-memory SQLite database. Integration tests exercise the API via `httpx.AsyncClient`. Coverage target is ≥ 80%.

## License

Internal project — see repository for details.
