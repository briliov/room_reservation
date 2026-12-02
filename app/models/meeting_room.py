"""SQLAlchemy model for meeting rooms."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin


class MeetingRoom(CommonMixin, Base):
    """Database model representing an office meeting room."""

    # Room name: up to 100 characters, unique and required
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
