"""Pydantic v2 schemas for the Agent entity."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from backend.app.models.agent import AgentStatus, AgentType


class AgentCreate(BaseModel):
    """Schema for creating a new agent."""

    name: str
    agent_type: AgentType


class AgentRead(BaseModel):
    """Schema for reading an agent."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    agent_type: AgentType
    status: AgentStatus
    created_at: datetime


class AgentRunResult(BaseModel):
    """Schema for the result of running an agent."""

    id: int
    status: AgentStatus
    message: str
