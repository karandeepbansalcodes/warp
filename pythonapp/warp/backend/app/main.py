"""FastAPI application factory."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from backend.app.config import get_settings
from backend.app.database import create_tables

# Import models so they register with Base.metadata
from backend.app.models import agent, evaluation, review, task  # noqa: F401
from backend.app.routers.agents import router as agents_router

FRONTEND_DIR = Path(__file__).resolve().parent.parent.parent / "frontend"


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Create database tables on startup."""
    await create_tables()
    yield


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(agents_router)


@app.get("/api/health")
async def health_check() -> dict[str, str]:
    """Health-check endpoint."""
    return {"status": "ok"}


# Serve frontend static files (must be last so it doesn't shadow API routes)
if FRONTEND_DIR.exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")
