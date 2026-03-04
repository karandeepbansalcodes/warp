"""Agent ORM model."""

import enum
from datetime import datetime

from sqlalchemy import DateTime, Enum, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database import Base


class AgentType(str, enum.Enum):
    """Types of agents available."""

    DEVELOPMENT = "DEVELOPMENT"
    CODE_REVIEW = "CODE_REVIEW"
    EVALUATOR = "EVALUATOR"


class AgentStatus(str, enum.Enum):
    """Possible statuses for an agent."""

    IDLE = "IDLE"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class Agent(Base):
    """Represents a development or code-review agent."""

    __tablename__ = "agents"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    agent_type: Mapped[AgentType] = mapped_column(
        Enum(AgentType), nullable=False
    )
    status: Mapped[AgentStatus] = mapped_column(
        Enum(AgentStatus), default=AgentStatus.IDLE, nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

    tasks: Mapped[list["Task"]] = relationship(  # noqa: F821
        back_populates="agent", cascade="all, delete-orphan"
    )
    reviews: Mapped[list["Review"]] = relationship(  # noqa: F821
        back_populates="agent", cascade="all, delete-orphan"
    )
    evaluations: Mapped[list["Evaluation"]] = relationship(  # noqa: F821
        back_populates="agent", cascade="all, delete-orphan"
    )
