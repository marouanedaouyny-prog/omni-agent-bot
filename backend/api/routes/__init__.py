"""Agent-related API routes."""
import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api/agents", tags=["agents"])


class AgentRequest(BaseModel):
    """Agent execution request."""
    task: str


class AgentResponse(BaseModel):
    """Agent response."""
    agent_type: str
    status: str
    result: str


@router.get("/")
async def list_agents():
    """List available agents."""
    try:
        from core import AgentFactory
        agents = AgentFactory.get_available_agents()
        return {"agents": agents}
    except Exception as e:
        logger.error(f"Error listing agents: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{agent_type}/execute")
async def execute_agent(agent_type: str, request: AgentRequest):
    """Execute an agent."""
    try:
        from core import AgentFactory
        agent = AgentFactory.create(agent_type)
        result = await agent.execute(request.task)
        return {
            "agent_type": agent_type,
            "status": "completed",
            "result": result
        }
    except ValueError as e:
        logger.error(f"Unknown agent: {agent_type}")
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error executing agent: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{agent_type}/status")
async def get_agent_status(agent_type: str):
    """Get agent status."""
    try:
        from core import AgentFactory
        agents = AgentFactory.get_available_agents()
        if agent_type not in agents:
            raise HTTPException(status_code=404, detail="Agent not found")
        
        return {
            "agent_type": agent_type,
            "status": "ready",
            "tools": ["file_ops", "shell", "browser", "search"]
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting status: {e}")
        raise HTTPException(status_code=500, detail=str(e))
