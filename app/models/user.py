"""SQLAlchemy model for user representation."""

from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable
from sqlalchemy import Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base


class User(SQLAlchemyBaseUserTable[int], Base):
    """Database model representing a user."""

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
