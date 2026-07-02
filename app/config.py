"""
Application configuration.
Loads environment variables using Pydantic Settings.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Stores all application settings.
    """

    groq_api_key: str
    chat_model: str = "llama-3.1-8b-instant"


    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


@lru_cache
def get_settings() -> Settings:
    """
    Returns a single Settings object.
    """
    return Settings()