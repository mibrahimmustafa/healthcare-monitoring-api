"""Application configuration."""
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "Healthcare Monitoring API"
    app_version: str = "1.0.0"
    debug: bool = False

    database_url: str = "postgresql://healthcare:healthcare@localhost:5432/healthcare"
    async_database_url: str = "postgresql+asyncpg://healthcare:healthcare@localhost:5432/healthcare"

    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24

    cors_origins: str = "http://localhost:3000,http://localhost:8080"
    sentry_dsn: str = ""

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]


@lru_cache
def get_settings() -> Settings:
    return Settings()