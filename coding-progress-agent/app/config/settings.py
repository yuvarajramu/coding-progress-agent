from functools import lru_cache
from pathlib import Path
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_env: str = Field(default="development", alias="APP_ENV")
    app_timezone: str = Field(default="Asia/Kolkata", alias="APP_TIMEZONE")
    database_path: Path = Field(
        default=Path("data/database/coding_progress.db"),
        alias="DATABASE_PATH",
    )
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )

@lru_cache
def get_settings() -> Settings:
    return Settings()
