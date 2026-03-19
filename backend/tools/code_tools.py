"""Code execution tool."""
import logging
import tempfile
from typing import Tuple

logger = logging.getLogger(__name__)


class CodeToolError(Exception):
    """Code tool error."""
    pass


class CodeTool:
    """Code execution tool."""
    
    @staticmethod
    def execute_python(code: str, timeout: int = 30) -> Tuple[str, str, int]:
        """
        Execute Python code.
        
        Args:
            code: Python code to execute
            timeout: Timeout in seconds
            
        Returns:
            Tuple of (stdout, stderr, return_code)
        """
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                f.flush()
                
                from tools.shell_tools import ShellTool
                stdout, stderr, code = ShellTool.execute(
                    f"python {f.name}",
                    timeout=timeout
                )
                logger.info("✓ Python code executed")
                return stdout, stderr, code
        except Exception as e:
            logger.error(f"Python execution error: {e}")
            raise CodeToolError(str(e))
    
    @staticmethod
    def execute_javascript(code: str) -> str:
        """Execute JavaScript code."""
        try:
            import subprocess
            import json
            
            # Use Node.js if available
            result = subprocess.run(
                ["node", "-e", code],
                capture_output=True,
                text=True,
                timeout=30
            )
            logger.info("✓ JavaScript code executed")
            return result.stdout
        except Exception as e:
            logger.error(f"JS execution error: {e}")
            raise CodeToolError(str(e))
