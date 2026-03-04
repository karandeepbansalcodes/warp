"""Repository for Review CRUD operations."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.review import Review, ReviewStatus


class ReviewRepository:
    """Async CRUD operations for the Review model."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, agent_id: int, file_path: str) -> Review:
        """Create a new review."""
        review = Review(agent_id=agent_id, file_path=file_path)
        self.session.add(review)
        await self.session.flush()
        await self.session.refresh(review)
        return review

    async def get_by_id(self, review_id: int) -> Review | None:
        """Get a review by ID."""
        return await self.session.get(Review, review_id)

    async def list_all(self) -> list[Review]:
        """List all reviews."""
        result = await self.session.execute(
            select(Review).order_by(Review.id)
        )
        return list(result.scalars().all())

    async def list_by_agent(self, agent_id: int) -> list[Review]:
        """List reviews for a specific agent."""
        result = await self.session.execute(
            select(Review)
            .where(Review.agent_id == agent_id)
            .order_by(Review.id)
        )
        return list(result.scalars().all())

    async def update_status(
        self,
        review_id: int,
        status: ReviewStatus,
        findings: str | None = None,
    ) -> Review | None:
        """Update a review's status and optional findings."""
        review = await self.get_by_id(review_id)
        if review:
            review.status = status
            if findings is not None:
                review.findings = findings
            await self.session.flush()
            await self.session.refresh(review)
        return review
