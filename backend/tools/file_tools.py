"""File operations tool."""
import os
import logging
from pathlib import Path
from typing import List, Optional

logger = logging.getLogger(__name__)


class FileToolError(Exception):
    """File tool error."""
    pass


class FileTool:
    """File operations tool."""
    
    @staticmethod
    def read_file(path: str) -> str:
        """Read file contents."""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            logger.error(f"Error reading {path}: {e}")
            raise FileToolError(f"Cannot read file: {e}")
    
    @staticmethod
    def write_file(path: str, content: str, append: bool = False) -> bool:
        """Write to file."""
        try:
            Path(path).parent.mkdir(parents=True, exist_ok=True)
            mode = 'a' if append else 'w'
            with open(path, mode, encoding='utf-8') as f:
                f.write(content)
            logger.info(f"✓ File written: {path}")
            return True
        except Exception as e:
            logger.error(f"Error writing {path}: {e}")
            raise FileToolError(f"Cannot write file: {e}")
    
    @staticmethod
    def list_directory(path: str) -> List[str]:
        """List directory contents."""
        try:
            return [f.name for f in Path(path).iterdir()]
        except Exception as e:
            logger.error(f"Error listing {path}: {e}")
            raise FileToolError(f"Cannot list directory: {e}")
    
    @staticmethod
    def create_directory(path: str) -> bool:
        """Create directory."""
        try:
            Path(path).mkdir(parents=True, exist_ok=True)
            logger.info(f"✓ Directory created: {path}")
            return True
        except Exception as e:
            logger.error(f"Error creating {path}: {e}")
            raise FileToolError(f"Cannot create directory: {e}")
    
    @staticmethod
    def delete_file(path: str) -> bool:
        """Delete file."""
        try:
            Path(path).unlink()
            logger.info(f"✓ File deleted: {path}")
            return True
        except Exception as e:
            logger.error(f"Error deleting {path}: {e}")
            raise FileToolError(f"Cannot delete file: {e}")
    
    @staticmethod
    def exists(path: str) -> bool:
        """Check if file/directory exists."""
        return Path(path).exists()
    
    @staticmethod
    def search_in_files(pattern: str, path: str) -> List[str]:
        """Search for pattern in files."""
        results = []
        try:
            for file_path in Path(path).rglob('*'):
                if file_path.is_file():
                    try:
                        content = file_path.read_text(encoding='utf-8', errors='ignore')
                        if pattern.lower() in content.lower():
                            results.append(str(file_path))
                    except:
                        pass
        except Exception as e:
            logger.error(f"Error searching: {e}")
        return results
