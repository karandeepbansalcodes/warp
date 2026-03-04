"""API routes for agents, tasks, reviews, and evaluations."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.database import get_db
from backend.app.models.agent import AgentType
from backend.app.schemas.agent import AgentCreate, AgentRead, AgentRunResult
from backend.app.schemas.evaluation import (
    EvaluationCreate,
    EvaluationRead,
)
from backend.app.schemas.review import ReviewCreate, ReviewRead
from backend.app.schemas.task import TaskCreate, TaskRead
from backend.app.services.dev_agent_service import DevAgentService
from backend.app.services.evaluator_agent_service import EvaluatorAgentService
from backend.app.services.review_agent_service import ReviewAgentService

router = APIRouter(prefix="/api/v1", tags=["agents"])


# ── Agents ────────────────────────────────────────────────────────────────────


@router.get("/agents", response_model=list[AgentRead])
async def list_agents(db: AsyncSession = Depends(get_db)) -> list[AgentRead]:
    """List all agents."""
    svc = DevAgentService(db)
    agents = await svc.list_agents()
    return [AgentRead.model_validate(a) for a in agents]


@router.post("/agents", response_model=AgentRead, status_code=201)
async def create_agent(
    payload: AgentCreate, db: AsyncSession = Depends(get_db)
) -> AgentRead:
    """Create a new agent of any type."""
    if payload.agent_type == AgentType.DEVELOPMENT:
        agent = await DevAgentService(db).create_agent(payload.name)
    elif payload.agent_type == AgentType.CODE_REVIEW:
        agent = await ReviewAgentService(db).create_agent(payload.name)
    elif payload.agent_type == AgentType.EVALUATOR:
        agent = await EvaluatorAgentService(db).create_agent(payload.name)
    else:
        raise HTTPException(status_code=400, detail="Unknown agent type")
    return AgentRead.model_validate(agent)


@router.get("/agents/{agent_id}", response_model=AgentRead)
async def get_agent(
    agent_id: int, db: AsyncSession = Depends(get_db)
) -> AgentRead:
    """Get a single agent by ID."""
    svc = DevAgentService(db)
    agent = await svc.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return AgentRead.model_validate(agent)


@router.post("/agents/{agent_id}/run", response_model=AgentRunResult)
async def run_agent(
    agent_id: int, db: AsyncSession = Depends(get_db)
) -> AgentRunResult:
    """Trigger an agent's execution workflow."""
    svc = DevAgentService(db)
    agent = await svc.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    if agent.agent_type == AgentType.DEVELOPMENT:
        result = await DevAgentService(db).run_agent(agent_id)
    elif agent.agent_type == AgentType.CODE_REVIEW:
        result = await ReviewAgentService(db).run_agent(agent_id)
    elif agent.agent_type == AgentType.EVALUATOR:
        result = await EvaluatorAgentService(db).run_agent(agent_id)
    else:
        raise HTTPException(status_code=400, detail="Unknown agent type")

    return AgentRunResult(
        id=int(result["id"]),
        status=agent.status,
        message=str(result["message"]),
    )


# ── Tasks ─────────────────────────────────────────────────────────────────────


@router.get("/tasks", response_model=list[TaskRead])
async def list_tasks(db: AsyncSession = Depends(get_db)) -> list[TaskRead]:
    """List all tasks."""
    tasks = await DevAgentService(db).list_tasks()
    return [TaskRead.model_validate(t) for t in tasks]


@router.post("/tasks", response_model=TaskRead, status_code=201)
async def create_task(
    payload: TaskCreate, db: AsyncSession = Depends(get_db)
) -> TaskRead:
    """Create a new development task."""
    task = await DevAgentService(db).create_task(
        agent_id=payload.agent_id,
        title=payload.title,
        description=payload.description,
    )
    return TaskRead.model_validate(task)


# ── Reviews ───────────────────────────────────────────────────────────────────


@router.get("/reviews", response_model=list[ReviewRead])
async def list_reviews(
    db: AsyncSession = Depends(get_db),
) -> list[ReviewRead]:
    """List all reviews."""
    reviews = await ReviewAgentService(db).list_reviews()
    return [ReviewRead.model_validate(r) for r in reviews]


@router.post("/reviews", response_model=ReviewRead, status_code=201)
async def create_review(
    payload: ReviewCreate, db: AsyncSession = Depends(get_db)
) -> ReviewRead:
    """Create a new code review."""
    review = await ReviewAgentService(db).create_review(
        agent_id=payload.agent_id, file_path=payload.file_path
    )
    return ReviewRead.model_validate(review)


# ── Evaluations ───────────────────────────────────────────────────────────────


@router.get("/evaluations", response_model=list[EvaluationRead])
async def list_evaluations(
    db: AsyncSession = Depends(get_db),
) -> list[EvaluationRead]:
    """List all evaluations."""
    evals = await EvaluatorAgentService(db).list_evaluations()
    return [EvaluationRead.model_validate(e) for e in evals]


@router.post("/evaluations", response_model=EvaluationRead, status_code=201)
async def create_evaluation(
    payload: EvaluationCreate, db: AsyncSession = Depends(get_db)
) -> EvaluationRead:
    """Record a new developer experience evaluation."""
    ev = await EvaluatorAgentService(db).create_evaluation(
        agent_id=payload.agent_id,
        project_name=payload.project_name,
        tool_name=payload.tool_name,
        went_well=payload.went_well,
        improvements=payload.improvements,
        details=payload.details,
        rating=payload.rating,
    )
    return EvaluationRead.model_validate(ev)
