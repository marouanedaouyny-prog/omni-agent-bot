"""Executor Agent - Executes tool-based tasks."""
import logging
from .base import BaseAgent
from core.llm_config import call_gemini

logger = logging.getLogger(__name__)


class ExecutorAgent(BaseAgent):
    """
    Executor agent.
    Executes tasks using available tools.
    """
    
    def __init__(self, **kwargs):
        super().__init__(name="Executor", **kwargs)
    
    async def execute(self, task: str) -> str:
        """
        Execute a task using available tools.
        
        Args:
            task: Task description
            
        Returns:
            str: Task result
        """
        logger.info(f"Executor executing: {task}")
        
        system_prompt = f"""You are the OmniAgent Executor.
Your role is to:
1. Execute tasks using available tools
2. Handle errors gracefully
3. Report progress and results
4. Use tools incrementally

Available tools: {list(self.tools.keys())}
"""
        
        try:
            result = call_gemini(task, system_prompt=system_prompt)
            logger.info(f"✓ Execution completed")
            return result
        except Exception as e:
            logger.error(f"Error in executor: {e}")
            raise
