"""Application configuration module."""

from pydantic import EmailStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env file."""

    app_title: str = 'Бронирование переговорок'
    app_description: str = 'Сервис для бронирования переговорных комнат'
    database_url: str = 'sqlite+aiosqlite:///./fastapi.db'
    secret: str = 'SECRET'
    first_superuser_email: EmailStr | None = None
    first_superuser_password: str | None = None

    model_config = SettingsConfigDict(env_file='.env', extra='ignore')


# Global settings instance used across the application
settings = Settings()
