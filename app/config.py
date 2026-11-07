"""Configuración centralizada (variables de entorno / archivo .env)."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Gemini
    gemini_api_key: str
    gemini_model: str = "gemini-flash-3.6"
    temperature: float = 0.3
    max_output_tokens: int = 1500

    # Base de conocimiento
    knowledge_dir: Path = BASE_DIR / "knowledge"

    # Sesiones en memoria
    session_ttl_seconds: int = 1800
    max_sessions: int = 1000

    # Rate limit por IP
    rate_limit_requests: int = 20
    rate_limit_window_seconds: int = 60

    # CORS (lista JSON en el .env)
    allowed_origins: list[str] = []


@lru_cache
def get_settings() -> Settings:
    return Settings()
