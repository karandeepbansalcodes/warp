"""E2E smoke tests — verify the site is running and serving correctly."""

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_health_check(client: AsyncClient) -> None:
    """GET /api/health returns ok."""
    resp = await client.get("/api/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_frontend_served(client: AsyncClient) -> None:
    """GET / returns the dashboard HTML."""
    resp = await client.get("/")
    assert resp.status_code == 200
    assert "Agent Dashboard" in resp.text


@pytest.mark.asyncio
async def test_api_docs_available(client: AsyncClient) -> None:
    """GET /docs returns the Swagger UI."""
    resp = await client.get("/docs")
    assert resp.status_code == 200
