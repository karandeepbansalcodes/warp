# Project Rules — Enterprise FastAPI Application

## Project Overview
This is an enterprise-grade Python application with a FastAPI backend, vanilla HTML/CSS/JS frontend, PostgreSQL database, and Docker-based local hosting.

## Architecture
- **Pattern**: Layered architecture — Router → Service → Repository → DB
- **Backend**: FastAPI with async SQLAlchemy, Pydantic v2 schemas, Alembic migrations
- **Frontend**: Vanilla HTML/CSS/JS SPA (no build toolchain), served via nginx
- **Database**: PostgreSQL (Docker), SQLite (local dev/test)

## Coding Standards

### Python
- Python 3.12+
- Use `async`/`await` for all database operations and API handlers
- Type hints required on all function signatures
- Use Pydantic v2 models for all request/response schemas
- Follow the Repository pattern — no direct DB queries in services or routes
- Use FastAPI's `Depends()` for dependency injection
- Docstrings required on all public classes and functions

### Formatting & Linting
- Formatter: `ruff format`
- Linter: `ruff check`
- Type checker: `mypy --strict`
- Line length: 88 characters
- Import sorting: isort-compatible (handled by ruff)

### Frontend
- No external JS frameworks — vanilla JS only
- Use `fetch()` for API calls
- All API calls go through `/api/v1/...`

## Testing
- Framework: `pytest` + `pytest-asyncio`
- Unit tests: mock the repository layer, test services
- Integration tests: use `httpx.AsyncClient` against a test SQLite DB
- Coverage target: ≥ 80%
- Test file naming: `test_<module>.py`
- Run tests: `make test` or `pytest backend/tests/`

## Git & Commits
- Branch from `main`
- Commit messages: conventional commits format (`feat:`, `fix:`, `docs:`, `test:`, `chore:`)
- Include `Co-Authored-By: Oz <oz-agent@warp.dev>` on AI-assisted commits
- Do NOT commit unless explicitly asked

## Project Commands
- `make dev` — Start all services locally via Docker Compose
- `make test` — Run full test suite with coverage
- `make lint` — Run ruff check + ruff format --check + mypy
- `make build` — Build Docker images
- `make down` — Stop and remove containers

## File Organization
- Backend code: `backend/app/`
- Tests: `backend/tests/`
- Frontend: `frontend/`
- Migrations: `backend/alembic/`
- CI/CD: `.github/workflows/`
- Docs & conversation log: `docs/`

## Key Dependencies
- fastapi, uvicorn, pydantic-settings
- sqlalchemy[asyncio], aiosqlite, asyncpg
- alembic
- pytest, pytest-asyncio, pytest-cov, httpx
- ruff, mypy
