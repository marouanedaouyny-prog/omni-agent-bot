"""Memory and context management tool."""
import logging
from typing import Any, Optional, List

logger = logging.getLogger(__name__)


class MemoryTool:
    """Memory management tool for storing and retrieving context."""
    
    def __init__(self):
        self.memory: dict = {}
    
    def save(self, key: str, value: Any) -> bool:
        """Save data to memory."""
        try:
            self.memory[key] = value
            logger.info(f"✓ Saved to memory: {key}")
            return True
        except Exception as e:
            logger.error(f"Memory save error: {e}")
            return False
    
    def retrieve(self, key: str) -> Optional[Any]:
        """Retrieve data from memory."""
        try:
            return self.memory.get(key)
        except Exception as e:
            logger.error(f"Memory retrieve error: {e}")
            return None
    
    def search(self, query: str) -> List[tuple]:
        """Search memory by key pattern."""
        try:
            results = []
            for key, value in self.memory.items():
                if query.lower() in key.lower():
                    results.append((key, value))
            return results
        except Exception as e:
            logger.error(f"Memory search error: {e}")
            return []
    
    def delete(self, key: str) -> bool:
        """Delete from memory."""
        try:
            if key in self.memory:
                del self.memory[key]
                logger.info(f"✓ Deleted from memory: {key}")
                return True
            return False
        except Exception as e:
            logger.error(f"Memory delete error: {e}")
            return False
    
    def clear(self) -> bool:
        """Clear all memory."""
        try:
            self.memory.clear()
            logger.info("✓ Memory cleared")
            return True
        except Exception as e:
            logger.error(f"Memory clear error: {e}")
            return False
    
    def list_keys(self) -> List[str]:
        """List all memory keys."""
        return list(self.memory.keys())
