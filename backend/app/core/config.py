from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "MCC API"
    environment: str = "development"
    api_prefix: str = "/api/v1"
    database_url: str
    
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    bootstrap_enabled: bool = False

    model_config = SettingsConfigDict(
        env_prefix="MCC_",
        env_file=".env",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
