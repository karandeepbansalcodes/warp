"""Service layer for the Evaluator Agent — assesses developer experience."""

from collections import Counter

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.agent import Agent, AgentStatus, AgentType
from backend.app.models.evaluation import Evaluation
from backend.app.repositories.agent_repo import AgentRepository
from backend.app.repositories.evaluation_repo import EvaluationRepository


class EvaluatorAgentService:
    """Business logic for the Evaluator Agent.

    Collects developer-experience observations across projects and tools,
    then produces aggregated summary reports.
    """

    def __init__(self, session: AsyncSession) -> None:
        self.agent_repo = AgentRepository(session)
        self.eval_repo = EvaluationRepository(session)

    async def create_agent(self, name: str) -> Agent:
        """Create a new evaluator agent."""
        return await self.agent_repo.create(
            name=name, agent_type=AgentType.EVALUATOR
        )

    async def create_evaluation(
        self,
        agent_id: int,
        project_name: str,
        tool_name: str,
        went_well: str,
        improvements: str,
        details: str,
        rating: int,
    ) -> Evaluation:
        """Record a new developer experience evaluation."""
        return await self.eval_repo.create(
            agent_id=agent_id,
            project_name=project_name,
            tool_name=tool_name,
            went_well=went_well,
            improvements=improvements,
            details=details,
            rating=rating,
        )

    async def list_evaluations(self) -> list[Evaluation]:
        """List all evaluations."""
        return await self.eval_repo.list_all()

    async def run_agent(self, agent_id: int) -> dict[str, object]:
        """Execute the evaluator agent — aggregate all evaluations into a summary.

        Returns a summary report with average rating, most-mentioned positives,
        and most-mentioned improvements across all recorded evaluations.
        """
        agent = await self.agent_repo.get_by_id(agent_id)
        if not agent:
            return {"id": agent_id, "status": "FAILED", "message": "Agent not found"}

        await self.agent_repo.update_status(agent_id, AgentStatus.RUNNING)

        evaluations = await self.eval_repo.list_all()

        if not evaluations:
            await self.agent_repo.update_status(agent_id, AgentStatus.COMPLETED)
            return {
                "id": agent_id,
                "status": AgentStatus.COMPLETED.value,
                "message": "No evaluations to summarise",
                "summary": {
                    "total_evaluations": 0,
                    "average_rating": 0.0,
                    "tools_evaluated": [],
                    "top_positives": [],
                    "top_improvements": [],
                },
            }

        total = len(evaluations)
        avg_rating = sum(e.rating for e in evaluations) / total
        tools = list({e.tool_name for e in evaluations})

        # Extract top recurring themes from went_well / improvements
        positives: Counter[str] = Counter()
        improvement_items: Counter[str] = Counter()
        for ev in evaluations:
            for line in ev.went_well.split("\n"):
                stripped = line.strip("- ").strip()
                if stripped:
                    positives[stripped] += 1
            for line in ev.improvements.split("\n"):
                stripped = line.strip("- ").strip()
                if stripped:
                    improvement_items[stripped] += 1

        top_positives = [item for item, _ in positives.most_common(5)]
        top_improvements = [item for item, _ in improvement_items.most_common(5)]

        await self.agent_repo.update_status(agent_id, AgentStatus.COMPLETED)
        return {
            "id": agent_id,
            "status": AgentStatus.COMPLETED.value,
            "message": f"Summarised {total} evaluation(s)",
            "summary": {
                "total_evaluations": total,
                "average_rating": round(avg_rating, 2),
                "tools_evaluated": tools,
                "top_positives": top_positives,
                "top_improvements": top_improvements,
            },
        }
