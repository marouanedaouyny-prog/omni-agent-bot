"""Orchestrator Agent - Main task manager."""
import logging
from typing import List
from .base import BaseAgent
from core.llm_config import call_gemini

logger = logging.getLogger(__name__)


class OrchestratorAgent(BaseAgent):
    """
    Main orchestrator agent.
    Decomposes tasks and delegates to specialized agents.
    """
    
    def __init__(self, **kwargs):
        super().__init__(name="Orchestrator", **kwargs)
        self.delegated_tasks: List[str] = []
    
    async def execute(self, task: str) -> str:
        """
        Analyze task and create execution plan.
        
        Args:
            task: User task description
            
        Returns:
            str: Execution plan
        """
        logger.info(f"Orchestrator processing: {task}")
        
        system_prompt = """You are the OmniAgent Orchestrator.
Your role is to:
1. Analyze user tasks
2. Break them into subtasks
3. Delegate to specialized agents (Planner, Executor, Research)
4. Track progress

Respond with a clear execution plan."""
        
        try:
            plan = call_gemini(task, system_prompt=system_prompt)
            logger.info(f"✓ Execution plan created")
            return plan
        except Exception as e:
            logger.error(f"Error in orchestrator: {e}")
            raise
    
    async def delegate_task(self, agent_type: str, subtask: str) -> str:
        """Delegate a subtask to an agent."""
        logger.info(f"Delegating to {agent_type}: {subtask}")
        self.delegated_tasks.append(f"{agent_type}:{subtask}")
        return f"Delegated to {agent_type}"
