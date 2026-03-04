"""Repository for Task CRUD operations."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.task import Task, TaskStatus


class TaskRepository:
    """Async CRUD operations for the Task model."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(
        self, agent_id: int, title: str, description: str = ""
    ) -> Task:
        """Create a new task."""
        task = Task(agent_id=agent_id, title=title, description=description)
        self.session.add(task)
        await self.session.flush()
        await self.session.refresh(task)
        return task

    async def get_by_id(self, task_id: int) -> Task | None:
        """Get a task by ID."""
        return await self.session.get(Task, task_id)

    async def list_all(self) -> list[Task]:
        """List all tasks."""
        result = await self.session.execute(select(Task).order_by(Task.id))
        return list(result.scalars().all())

    async def list_by_agent(self, agent_id: int) -> list[Task]:
        """List tasks for a specific agent."""
        result = await self.session.execute(
            select(Task).where(Task.agent_id == agent_id).order_by(Task.id)
        )
        return list(result.scalars().all())

    async def update_status(
        self, task_id: int, status: TaskStatus, result: str | None = None
    ) -> Task | None:
        """Update a task's status and optional result."""
        task = await self.get_by_id(task_id)
        if task:
            task.status = status
            if result is not None:
                task.result = result
            await self.session.flush()
            await self.session.refresh(task)
        return task
