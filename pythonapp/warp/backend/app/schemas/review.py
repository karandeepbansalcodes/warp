"""Pydantic v2 schemas for the Review entity."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from backend.app.models.review import ReviewStatus


class ReviewCreate(BaseModel):
    """Schema for creating a new review."""

    agent_id: int
    file_path: str


class ReviewRead(BaseModel):
    """Schema for reading a review."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    agent_id: int
    file_path: str
    status: ReviewStatus
    findings: str | None
    created_at: datetime
