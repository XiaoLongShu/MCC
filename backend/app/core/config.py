from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    app_name: str = "MCC API"
    environment: str = "development"
    api_prefix: str = "/api/v1"

    database_host: str = "localhost"
    database_port: int = 5432
    database_name: str = "mcc"
    database_user: str = "mcc"
    database_password: SecretStr = SecretStr("mcc_dev_only")

    model_config = SettingsConfigDict(
        env_prefix="MCC_",
        env_file=".env",
        extra="ignore",
    )

    @property
    def database_url(self) -> URL:
        """Build a safely escaped SQLAlchemy URL from individual settings."""
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.database_user,
            password=self.database_password.get_secret_value(),
            host=self.database_host,
            port=self.database_port,
            database=self.database_name,
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
