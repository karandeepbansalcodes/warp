"""Repository for Evaluation CRUD operations."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.evaluation import Evaluation


class EvaluationRepository:
    """Async CRUD operations for the Evaluation model."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self,
        agent_id: int,
        project_name: str,
        tool_name: str,
        went_well: str,
        improvements: str,
        details: str,
        rating: int,
    ) -> Evaluation:
        """Create a new evaluation."""
        evaluation = Evaluation(
            agent_id=agent_id,
            project_name=project_name,
            tool_name=tool_name,
            went_well=went_well,
            improvements=improvements,
            details=details,
            rating=rating,
        )
        self.session.add(evaluation)
        await self.session.flush()
        await self.session.refresh(evaluation)
        return evaluation

    async def get_by_id(self, evaluation_id: int) -> Evaluation | None:
        """Get an evaluation by ID."""
        return await self.session.get(Evaluation, evaluation_id)

    async def list_all(self) -> list[Evaluation]:
        """List all evaluations."""
        result = await self.session.execute(
            select(Evaluation).order_by(Evaluation.id)
        )
        return list(result.scalars().all())

    async def list_by_agent(self, agent_id: int) -> list[Evaluation]:
        """List evaluations for a specific agent."""
        result = await self.session.execute(
            select(Evaluation)
            .where(Evaluation.agent_id == agent_id)
            .order_by(Evaluation.id)
        )
        return list(result.scalars().all())
