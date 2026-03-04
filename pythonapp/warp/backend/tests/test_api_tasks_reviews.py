"""Integration tests for task and review endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_and_list_tasks(client: AsyncClient) -> None:
    """POST /api/v1/tasks creates a task; GET lists it."""
    agent = await client.post(
        "/api/v1/agents",
        json={"name": "Dev1", "agent_type": "DEVELOPMENT"},
    )
    agent_id = agent.json()["id"]

    resp = await client.post(
        "/api/v1/tasks",
        json={"agent_id": agent_id, "title": "Write parser"},
    )
    assert resp.status_code == 201
    assert resp.json()["title"] == "Write parser"

    listing = await client.get("/api/v1/tasks")
    assert listing.status_code == 200
    assert any(t["title"] == "Write parser" for t in listing.json())


@pytest.mark.asyncio
async def test_create_and_list_reviews(client: AsyncClient) -> None:
    """POST /api/v1/reviews creates a review; GET lists it."""
    agent = await client.post(
        "/api/v1/agents",
        json={"name": "Reviewer1", "agent_type": "CODE_REVIEW"},
    )
    agent_id = agent.json()["id"]

    resp = await client.post(
        "/api/v1/reviews",
        json={"agent_id": agent_id, "file_path": "src/main.py"},
    )
    assert resp.status_code == 201
    assert resp.json()["file_path"] == "src/main.py"

    listing = await client.get("/api/v1/reviews")
    assert listing.status_code == 200
    assert any(r["file_path"] == "src/main.py" for r in listing.json())
