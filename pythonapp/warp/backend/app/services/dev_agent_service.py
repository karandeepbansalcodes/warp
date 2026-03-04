"""Service layer for the Development Agent."""

import asyncio
import random

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.agent import Agent, AgentStatus, AgentType
from backend.app.models.task import Task, TaskStatus
from backend.app.repositories.agent_repo import AgentRepository
from backend.app.repositories.task_repo import TaskRepository


class DevAgentService:
    """Business logic for the Development Agent workflow."""

    def __init__(self, session: AsyncSession) -> None:
        self.agent_repo = AgentRepository(session)
        self.task_repo = TaskRepository(session)

    async def create_agent(self, name: str) -> Agent:
        """Create a new development agent."""
        return await self.agent_repo.create(
            name=name, agent_type=AgentType.DEVELOPMENT
        )

    async def get_agent(self, agent_id: int) -> Agent | None:
        """Get a development agent by ID."""
        return await self.agent_repo.get_by_id(agent_id)

    async def list_agents(self) -> list[Agent]:
        """List all agents."""
        return await self.agent_repo.list_all()

    async def create_task(
        self, agent_id: int, title: str, description: str = ""
    ) -> Task:
        """Create a task for a development agent."""
        return await self.task_repo.create(
            agent_id=agent_id, title=title, description=description
        )

    async def list_tasks(self) -> list[Task]:
        """List all tasks."""
        return await self.task_repo.list_all()

    async def run_agent(self, agent_id: int) -> dict[str, str | int]:
        """Execute the development agent workflow.

        Simulates code generation by processing all pending tasks.
        """
        agent = await self.agent_repo.get_by_id(agent_id)
        if not agent:
            return {"id": agent_id, "status": "FAILED", "message": "Agent not found"}

        await self.agent_repo.update_status(agent_id, AgentStatus.RUNNING)

        tasks = await self.task_repo.list_by_agent(agent_id)
        pending = [t for t in tasks if t.status == TaskStatus.PENDING]

        completed_count = 0
        for task in pending:
            await self.task_repo.update_status(task.id, TaskStatus.IN_PROGRESS)
            await asyncio.sleep(0.05)

            snippets = [
                f"def {task.title.lower().replace(' ', '_')}():\n    pass",
                f"class {task.title.replace(' ', '')}:\n    ...",
                f"# Implementation for: {task.title}\nprint('done')",
            ]
            result = random.choice(snippets)  # noqa: S311
            await self.task_repo.update_status(task.id, TaskStatus.DONE, result=result)
            completed_count += 1

        await self.agent_repo.update_status(agent_id, AgentStatus.COMPLETED)
        return {
            "id": agent_id,
            "status": AgentStatus.COMPLETED.value,
            "message": f"Completed {completed_count} task(s)",
        }
