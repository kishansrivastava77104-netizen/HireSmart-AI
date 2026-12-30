from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "HireSmart AI"
    app_version: str = "0.1.0"
    database_url: str = "sqlite:///./hiresmart.db"  # swap with postgres later


@lru_cache
def get_settings() -> Settings:
    return Settings()
