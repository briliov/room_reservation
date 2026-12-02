"""Database connection and async engine configuration module."""

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import settings

# Create an asynchronous SQLAlchemy engine using the database URL from settings
engine = create_async_engine(settings.database_url)

# Factory for creating asynchronous database sessions
AsyncSessionLocal: async_sessionmaker[AsyncSession] = async_sessionmaker(
    engine, expire_on_commit=False
)
