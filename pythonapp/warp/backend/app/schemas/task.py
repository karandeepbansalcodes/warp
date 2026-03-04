"""Pydantic v2 schemas for the Task entity."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from backend.app.models.task import TaskStatus


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    agent_id: int
    title: str
    description: str = ""


class TaskRead(BaseModel):
    """Schema for reading a task."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    agent_id: int
    title: str
    description: str
    status: TaskStatus
    result: str | None
    created_at: datetime
