from functools import lru_cache
from typing import Literal

from pydantic import AnyHttpUrl, Field, TypeAdapter, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_URL_ADAPTER = TypeAdapter(AnyHttpUrl)
_USER_ID_PLACEHOLDERS = {"", "<your-user-id>", "<your-real-user-id>"}


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables or a local .env file."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="SPORTY_",
        extra="ignore",
        validate_default=True,
    )

    base_url: str = Field(default="https://qae-assignment-tau.vercel.app")
    user_id: str = ""
    browser: Literal["chrome"] = "chrome"
    headless: bool = True
    verify_ssl: bool = True
    timeout_seconds: int = Field(default=10, ge=1, le=60)
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    @field_validator("base_url")
    @classmethod
    def validate_base_url(cls, value: str) -> str:
        return str(_URL_ADAPTER.validate_python(value)).rstrip("/")

    @field_validator("user_id")
    @classmethod
    def validate_user_id(cls, value: str) -> str:
        normalized_value = value.strip()
        if normalized_value in _USER_ID_PLACEHOLDERS:
            raise ValueError(
                "SPORTY_USER_ID must be set to a real user id. "
                "Update your .env file or set SPORTY_USER_ID in the test run environment."
            )
        return normalized_value


@lru_cache
def get_settings() -> Settings:
    return Settings()
