"""Pydantic v2 schemas for the Evaluation entity."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EvaluationCreate(BaseModel):
    """Schema for creating a new evaluation."""

    agent_id: int
    project_name: str
    tool_name: str
    went_well: str = ""
    improvements: str = ""
    details: str = ""
    rating: int = Field(ge=1, le=5)


class EvaluationRead(BaseModel):
    """Schema for reading an evaluation."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    agent_id: int
    project_name: str
    tool_name: str
    went_well: str
    improvements: str
    details: str
    rating: int
    created_at: datetime


class EvaluationSummary(BaseModel):
    """Aggregated summary produced by the Evaluator Agent."""

    total_evaluations: int
    average_rating: float
    tools_evaluated: list[str]
    top_positives: list[str]
    top_improvements: list[str]
