from pydantic_settings import BaseSettings, SettingsConfigDict


class _Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="src/common/.env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    CTX_SECRET: str


Settings = _Settings()
