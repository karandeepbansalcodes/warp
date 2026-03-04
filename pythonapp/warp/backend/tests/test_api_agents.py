"""Integration tests for agent endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_dev_agent(client: AsyncClient) -> None:
    """POST /api/v1/agents creates a DEVELOPMENT agent."""
    resp = await client.post(
        "/api/v1/agents",
        json={"name": "Dev Bot", "agent_type": "DEVELOPMENT"},
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["name"] == "Dev Bot"
    assert data["agent_type"] == "DEVELOPMENT"
    assert data["status"] == "IDLE"


@pytest.mark.asyncio
async def test_create_review_agent(client: AsyncClient) -> None:
    """POST /api/v1/agents creates a CODE_REVIEW agent."""
    resp = await client.post(
        "/api/v1/agents",
        json={"name": "Review Bot", "agent_type": "CODE_REVIEW"},
    )
    assert resp.status_code == 201
    assert resp.json()["agent_type"] == "CODE_REVIEW"


@pytest.mark.asyncio
async def test_create_evaluator_agent(client: AsyncClient) -> None:
    """POST /api/v1/agents creates an EVALUATOR agent."""
    resp = await client.post(
        "/api/v1/agents",
        json={"name": "DX Evaluator", "agent_type": "EVALUATOR"},
    )
    assert resp.status_code == 201
    assert resp.json()["agent_type"] == "EVALUATOR"


@pytest.mark.asyncio
async def test_list_agents(client: AsyncClient) -> None:
    """GET /api/v1/agents returns all agents."""
    await client.post(
        "/api/v1/agents",
        json={"name": "A1", "agent_type": "DEVELOPMENT"},
    )
    resp = await client.get("/api/v1/agents")
    assert resp.status_code == 200
    assert len(resp.json()) >= 1


@pytest.mark.asyncio
async def test_get_agent(client: AsyncClient) -> None:
    """GET /api/v1/agents/{id} returns a single agent."""
    create = await client.post(
        "/api/v1/agents",
        json={"name": "Lookup", "agent_type": "DEVELOPMENT"},
    )
    agent_id = create.json()["id"]
    resp = await client.get(f"/api/v1/agents/{agent_id}")
    assert resp.status_code == 200
    assert resp.json()["name"] == "Lookup"


@pytest.mark.asyncio
async def test_get_agent_not_found(client: AsyncClient) -> None:
    """GET /api/v1/agents/999 returns 404."""
    resp = await client.get("/api/v1/agents/999")
    assert resp.status_code == 404


@pytest.mark.asyncio
async def test_run_dev_agent(client: AsyncClient) -> None:
    """POST /api/v1/agents/{id}/run executes a development agent."""
    create = await client.post(
        "/api/v1/agents",
        json={"name": "Runner", "agent_type": "DEVELOPMENT"},
    )
    agent_id = create.json()["id"]
    # Add a task first
    await client.post(
        "/api/v1/tasks",
        json={"agent_id": agent_id, "title": "Build login"},
    )
    resp = await client.post(f"/api/v1/agents/{agent_id}/run")
    assert resp.status_code == 200
    assert "Completed" in resp.json()["message"]
