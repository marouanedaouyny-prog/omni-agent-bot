"""Research Agent - Gathers information from web."""
import logging
from .base import BaseAgent
from core.llm_config import call_gemini

logger = logging.getLogger(__name__)


class ResearchAgent(BaseAgent):
    """
    Research agent.
    Gathers information from web and documents.
    """
    
    def __init__(self, **kwargs):
        super().__init__(name="Research", **kwargs)
    
    async def execute(self, task: str) -> str:
        """
        Research and gather information.
        
        Args:
            task: Research query
            
        Returns:
            str: Research findings
        """
        logger.info(f"Research agent querying: {task}")
        
        system_prompt = """You are the OmniAgent Research Agent.
Your role is to:
1. Search for relevant information
2. Summarize findings
3. Cite sources
4. Identify gaps in understanding

Provide comprehensive research results."""
        
        try:
            findings = call_gemini(task, system_prompt=system_prompt)
            logger.info(f"✓ Research completed")
            return findings
        except Exception as e:
            logger.error(f"Error in research agent: {e}")
            raise
