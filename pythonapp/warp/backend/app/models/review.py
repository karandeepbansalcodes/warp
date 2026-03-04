"""Review ORM model."""

import enum
from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.database import Base


class ReviewStatus(str, enum.Enum):
    """Possible statuses for a code review."""

    PENDING = "PENDING"
    PASSED = "PASSED"
    FAILED = "FAILED"


class Review(Base):
    """Represents a code review performed by an agent."""

    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    agent_id: Mapped[int] = mapped_column(
        ForeignKey("agents.id"), nullable=False
    )
    file_path: Mapped[str] = mapped_column(String(1000), nullable=False)
    status: Mapped[ReviewStatus] = mapped_column(
        Enum(ReviewStatus), default=ReviewStatus.PENDING, nullable=False
    )
    findings: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

    agent: Mapped["Agent"] = relationship(back_populates="reviews")  # noqa: F821
