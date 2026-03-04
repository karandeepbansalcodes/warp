"""Service layer for the Code Review & Testing Agent."""

import asyncio
import random

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.agent import Agent, AgentStatus, AgentType
from backend.app.models.review import Review, ReviewStatus
from backend.app.repositories.agent_repo import AgentRepository
from backend.app.repositories.review_repo import ReviewRepository


class ReviewAgentService:
    """Business logic for the Code Review Agent workflow."""

    def __init__(self, session: AsyncSession) -> None:
        self.agent_repo = AgentRepository(session)
        self.review_repo = ReviewRepository(session)

    async def create_agent(self, name: str) -> Agent:
        """Create a new code review agent."""
        return await self.agent_repo.create(
            name=name, agent_type=AgentType.CODE_REVIEW
        )

    async def create_review(self, agent_id: int, file_path: str) -> Review:
        """Create a review for a code review agent."""
        return await self.review_repo.create(agent_id=agent_id, file_path=file_path)

    async def list_reviews(self) -> list[Review]:
        """List all reviews."""
        return await self.review_repo.list_all()

    async def run_agent(self, agent_id: int) -> dict[str, str | int]:
        """Execute the code review agent workflow.

        Simulates code review by analysing pending reviews.
        """
        agent = await self.agent_repo.get_by_id(agent_id)
        if not agent:
            return {"id": agent_id, "status": "FAILED", "message": "Agent not found"}

        await self.agent_repo.update_status(agent_id, AgentStatus.RUNNING)

        reviews = await self.review_repo.list_by_agent(agent_id)
        pending = [r for r in reviews if r.status == ReviewStatus.PENDING]

        reviewed_count = 0
        for review in pending:
            await asyncio.sleep(0.05)

            passed = random.random() > 0.3  # noqa: S311
            if passed:
                await self.review_repo.update_status(
                    review.id, ReviewStatus.PASSED, findings="No issues found."
                )
            else:
                issues = random.choice([  # noqa: S311
                    "Missing type hints on line 12",
                    "Function too long (>50 lines)",
                    "Unused import detected",
                    "Missing docstring on public method",
                ])
                await self.review_repo.update_status(
                    review.id, ReviewStatus.FAILED, findings=issues
                )
            reviewed_count += 1

        await self.agent_repo.update_status(agent_id, AgentStatus.COMPLETED)
        return {
            "id": agent_id,
            "status": AgentStatus.COMPLETED.value,
            "message": f"Reviewed {reviewed_count} file(s)",
        }
