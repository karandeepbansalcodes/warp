# AI Coding Agent Evaluation — Warp

## Overview
- **Tool**: Warp (Agentic Development Environment)
- **Project**: Enterprise Python App (FastAPI + vanilla JS frontend)
- **Evaluator**: Human developer
- **Date started**: 2026-03-03

## Evaluation criteria
1. **Code generation quality** — correctness, structure, adherence to patterns
2. **Debugging capability** — ability to diagnose and fix issues
3. **Autonomy** — how much hand-holding the agent needs
4. **Context awareness** — does it understand the codebase and prior decisions?
5. **Developer experience (DX)** — friction, speed, communication clarity
6. **Recovery from errors** — does it loop or self-correct?

## Observations

### What went well
- **Terminal ↔ Agent switch**: Smooth transition between terminal commands and agent-driven workflows.
- **TODO tracking**: Persistent TODO list helps track multi-step work across the session.
- **Diff tracking**: Diffs are tracked and visible, making it easy to review what changed.
- **pytest fix**: Agent correctly diagnosed the root cause of the async test hangs (deprecated event_loop fixture + double-commit deadlock) and fixed it in one pass.
- **Code structure**: Generated code follows clean layered architecture with proper async patterns.

### What needs improvement
- **No VS Code integration**: Warp doesn't integrate with VS Code, which limits the workflow for developers who use VS Code as their primary editor.
- **pytest loop (agent behavior)**: The agent previously went in circles trying to fix failing tests — repeatedly attempting the same approach without changing strategy. This is an agent-level issue, not a code issue.
- **Process getting stuck**: When things fail, the agent sometimes doesn't know when to stop and ask for help.

### Key metrics
- Tests fixed: 15/15 passing (from 0 — previously hanging)
- Time to fix pytest: ~5 minutes (research + single edit pass)

## Rating (so far)
- Code quality: 4/5
- Debugging: 4/5
- Autonomy: 3/5 (needed prompting to create tracking files)
- Context awareness: 4/5
- DX: 3/5
- Error recovery: 2/5 (prior session looping)

## Running notes
_Updated as the session progresses._
