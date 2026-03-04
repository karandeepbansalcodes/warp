"""Repository for Agent CRUD operations."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.agent import Agent, AgentStatus, AgentType


class AgentRepository:
    """Async CRUD operations for the Agent model."""

    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, name: str, agent_type: AgentType) -> Agent:
        """Create a new agent."""
        agent = Agent(name=name, agent_type=agent_type)
        self.session.add(agent)
        await self.session.flush()
        await self.session.refresh(agent)
        return agent

    async def get_by_id(self, agent_id: int) -> Agent | None:
        """Get an agent by ID."""
        return await self.session.get(Agent, agent_id)

    async def list_all(self) -> list[Agent]:
        """List all agents."""
        result = await self.session.execute(select(Agent).order_by(Agent.id))
        return list(result.scalars().all())

    async def update_status(
        self, agent_id: int, status: AgentStatus
    ) -> Agent | None:
        """Update an agent's status."""
        agent = await self.get_by_id(agent_id)
        if agent:
            agent.status = status
            await self.session.flush()
            await self.session.refresh(agent)
        return agent
