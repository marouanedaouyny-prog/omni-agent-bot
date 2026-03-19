"""Base agent class."""
import logging
from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Base class for all agents."""
    
    def __init__(self, name: str, **kwargs):
        self.name = name
        self.context: Dict[str, Any] = {}
        self.tools: Dict[str, callable] = {}
    
    @abstractmethod
    async def execute(self, task: str) -> str:
        """
        Execute a task.
        
        Args:
            task: Description of the task to execute
            
        Returns:
            str: Result of execution
        """
        pass
    
    def register_tool(self, name: str, tool: callable):
        """Register a tool for this agent."""
        self.tools[name] = tool
        logger.info(f"✓ Tool '{name}' registered for agent '{self.name}'")
    
    def set_context(self, key: str, value: Any):
        """Store context data."""
        self.context[key] = value
    
    def get_context(self, key: str) -> Optional[Any]:
        """Retrieve context data."""
        return self.context.get(key)
    
    async def initialize(self):
        """Initialize the agent."""
        logger.info(f"✓ Agent '{self.name}' initialized")
