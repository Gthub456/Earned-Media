from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Earned Media Intelligence Engine"
    database_url: str = "sqlite:///./earned_media.db"
    news_api_key: str | None = None
    openai_api_key: str | None = None
    embedding_provider: str = "none"
    llm_provider: str = "none"
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()
