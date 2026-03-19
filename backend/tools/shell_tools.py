"""Shell command execution tool."""
import subprocess
import logging
from typing import Tuple

logger = logging.getLogger(__name__)


class ShellToolError(Exception):
    """Shell tool error."""
    pass


class ShellTool:
    """Shell command execution tool."""
    
    @staticmethod
    def execute(
        command: str,
        timeout: int = 300,
        cwd: str = None,
        shell: bool = True
    ) -> Tuple[str, str, int]:
        """
        Execute shell command.
        
        Args:
            command: Command to execute
            timeout: Timeout in seconds
            cwd: Working directory
            shell: Use shell
            
        Returns:
            Tuple of (stdout, stderr, return_code)
        """
        try:
            result = subprocess.run(
                command,
                shell=shell,
                cwd=cwd,
                timeout=timeout,
                capture_output=True,
                text=True
            )
            logger.info(f"✓ Command executed: {command}")
            return result.stdout, result.stderr, result.returncode
        except subprocess.TimeoutExpired:
            logger.error(f"Command timeout: {command}")
            raise ShellToolError(f"Command timed out after {timeout}s")
        except Exception as e:
            logger.error(f"Error executing: {e}")
            raise ShellToolError(f"Command execution failed: {e}")
    
    @staticmethod
    def install_package(package_name: str) -> bool:
        """Install Python package."""
        try:
            stdout, stderr, code = ShellTool.execute(
                f"pip install {package_name}",
                timeout=120
            )
            if code == 0:
                logger.info(f"✓ Package installed: {package_name}")
                return True
            else:
                logger.error(f"Package install failed: {stderr}")
                return False
        except Exception as e:
            logger.error(f"Error installing package: {e}")
            return False
