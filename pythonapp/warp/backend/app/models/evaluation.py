"""Evaluation ORM model for developer experience assessments."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database import Base


class Evaluation(Base):
    """Represents a developer experience evaluation of an agentic coding assistant."""

    __tablename__ = "evaluations"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    agent_id: Mapped[int] = mapped_column(
        ForeignKey("agents.id"), nullable=False
    )
    project_name: Mapped[str] = mapped_column(String(500), nullable=False)
    tool_name: Mapped[str] = mapped_column(String(255), nullable=False)
    went_well: Mapped[str] = mapped_column(Text, default="", nullable=False)
    improvements: Mapped[str] = mapped_column(Text, default="", nullable=False)
    details: Mapped[str] = mapped_column(Text, default="", nullable=False)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

    agent: Mapped["Agent"] = relationship(  # noqa: F821
        back_populates="evaluations"
    )
