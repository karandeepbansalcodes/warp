"""Integration tests for evaluation endpoints."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_evaluation(client: AsyncClient) -> None:
    """POST /api/v1/evaluations records a DX evaluation."""
    agent = await client.post(
        "/api/v1/agents",
        json={"name": "DX Eval", "agent_type": "EVALUATOR"},
    )
    agent_id = agent.json()["id"]

    resp = await client.post(
        "/api/v1/evaluations",
        json={
            "agent_id": agent_id,
            "project_name": "agent-dashboard",
            "tool_name": "Warp",
            "went_well": "Persistent TODO list\nPersistent diff list",
            "improvements": "No auto-scroll on plans\nDiffs block conversation",
            "details": "Overall productive session with some UX friction",
            "rating": 4,
        },
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["tool_name"] == "Warp"
    assert data["rating"] == 4


@pytest.mark.asyncio
async def test_list_evaluations(client: AsyncClient) -> None:
    """GET /api/v1/evaluations returns all evaluations."""
    agent = await client.post(
        "/api/v1/agents",
        json={"name": "DX Eval 2", "agent_type": "EVALUATOR"},
    )
    agent_id = agent.json()["id"]

    await client.post(
        "/api/v1/evaluations",
        json={
            "agent_id": agent_id,
            "project_name": "test-proj",
            "tool_name": "Cursor",
            "went_well": "Fast completions",
            "improvements": "High memory usage",
            "details": "",
            "rating": 3,
        },
    )
    resp = await client.get("/api/v1/evaluations")
    assert resp.status_code == 200
    assert len(resp.json()) >= 1


@pytest.mark.asyncio
async def test_run_evaluator_agent(client: AsyncClient) -> None:
    """POST /api/v1/agents/{id}/run on evaluator produces a summary."""
    agent = await client.post(
        "/api/v1/agents",
        json={"name": "Summary Bot", "agent_type": "EVALUATOR"},
    )
    agent_id = agent.json()["id"]

    # Add an evaluation first
    await client.post(
        "/api/v1/evaluations",
        json={
            "agent_id": agent_id,
            "project_name": "demo",
            "tool_name": "Warp",
            "went_well": "Good agent UX",
            "improvements": "Auto-scroll needed",
            "details": "Solid experience",
            "rating": 4,
        },
    )

    resp = await client.post(f"/api/v1/agents/{agent_id}/run")
    assert resp.status_code == 200
    data = resp.json()
    assert "Summarised" in data["message"] or "Completed" in data["message"]
