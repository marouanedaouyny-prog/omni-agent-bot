"""Planner Agent - Creates execution plans."""
import logging
from .base import BaseAgent
from core.llm_config import call_gemini

logger = logging.getLogger(__name__)


class PlannerAgent(BaseAgent):
    """
    Planner agent.
    Analyzes requirements and creates detailed execution plans.
    """
    
    def __init__(self, **kwargs):
        super().__init__(name="Planner", **kwargs)
    
    async def execute(self, task: str) -> str:
        """
        Create a detailed plan for task execution.
        
        Args:
            task: Task description
            
        Returns:
            str: Detailed execution plan
        """
        logger.info(f"Planner analyzing: {task}")
        
        system_prompt = """You are the OmniAgent Planner.
Your role is to:
1. Analyze task requirements
2. Identify dependencies and risks
3. Create step-by-step execution plans
4. Estimate resource needs

Provide a structured plan with clear steps."""
        
        try:
            plan = call_gemini(task, system_prompt=system_prompt)
            logger.info(f"✓ Plan created")
            return plan
        except Exception as e:
            logger.error(f"Error in planner: {e}")
            raise
