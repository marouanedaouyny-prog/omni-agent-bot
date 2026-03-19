"""Factory for creating agent instances."""
import logging
from typing import Type, Dict, Any

logger = logging.getLogger(__name__)


class AgentFactory:
    """Factory for creating and managing agent instances."""
    
    _agents: Dict[str, Type] = {}
    
    @classmethod
    def register(cls, name: str, agent_class: Type):
        """Register an agent class."""
        cls._agents[name] = agent_class
        logger.info(f"✓ Registered agent: {name}")
    
    @classmethod
    def create(cls, agent_type: str, **kwargs) -> Any:
        """
        Create an agent instance.
        
        Args:
            agent_type: Type of agent to create
            **kwargs: Arguments to pass to agent constructor
            
        Returns:
            Agent instance
        """
        if agent_type not in cls._agents:
            raise ValueError(f"Unknown agent type: {agent_type}")
        
        agent_class = cls._agents[agent_type]
        return agent_class(**kwargs)
    
    @classmethod
    def get_available_agents(cls) -> list:
        """Get list of available agent types."""
        return list(cls._agents.keys())
