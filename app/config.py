from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    mysql_user: str = Field(..., alias="MYSQL_USER")
    mysql_password: str = Field(..., alias="MYSQL_PASSWORD")
    mysql_host: str = Field(..., alias="MYSQL_HOST")
    mysql_port: int = Field(..., alias="MYSQL_PORT")
    mysql_schema: str = Field(..., alias="MYSQL_SCHEMA")


@lru_cache
def get_settings() -> Settings:
    return Settings()
