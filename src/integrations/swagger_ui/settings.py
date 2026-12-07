from pydantic_settings import BaseSettings, SettingsConfigDict


class _Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="SWAGGER_UI_",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    TAB_ID_HEADER: str = "X-Tab-ID"
    TAB_ID_ENABLED: bool = True

Settings = _Settings()
