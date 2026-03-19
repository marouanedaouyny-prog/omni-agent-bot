"""Configuration management for OmniAgent."""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Main application settings."""

    # API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_TITLE: str = "OmniAgent API"
    API_VERSION: str = "0.1.0"

    # LLM Configuration
    GEMINI_API_KEY: Optional[str] = None
    LLM_MODEL: str = "gemini-2.5-flash"
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 4096

    # Database
    DATABASE_URL: str = "sqlite:///./omniagent.db"
    
    # Security
    ALLOW_SHELL_ACCESS: bool = True
    SANDBOX_MODE: bool = False

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"


settings = Settings()
