from pydantic_settings import BaseSettings, SettingsConfigDict


class _Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="LLM_APP_",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    TITLE: str = "Models API"

Settings = _Settings()
