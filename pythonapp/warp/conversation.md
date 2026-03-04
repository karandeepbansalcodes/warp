# Conversation Log — Agent Dashboard (Warp Eval)

## Context
This project is part of an AI coding agents evaluation. Goal: build an “enterprise-style” Python application with a FastAPI backend and a frontend.

## Initial state found in repo
- FastAPI backend already present with layered architecture:
  Router → Service → Repository → DB (async SQLAlchemy)
- Vanilla HTML/CSS/JS frontend already present (Agent Dashboard)
- Existing API + tests for:
  - Agents (Development / Code Review / Evaluator)
  - Tasks
  - Reviews
  - Evaluations

## Key user evaluation notes (so far)
### Good
- Switching from terminal-style interactions to agent-style interactions.
- Tracking TODOs and diffs.

### Bad
- Not integrated with VS Code.
- pytest runs previously got stuck / went in circles (async loop issues + agent behavior loops).

## Work completed (this session)
- 2026-03-03: Investigated pytest hangs and fixed async fixture configuration.
  - Removed deprecated custom event loop fixture.
  - Set pytest-asyncio loop scope in config.
  - Simplified DB override to avoid deadlocks.
  - Result: tests pass locally.

## Next steps
- Continue evaluation tracking as changes are made.
- Backend enhancements (DELETE endpoints, evaluation summary endpoint).
- Frontend enhancements (loading/errors, summary display, delete actions).
