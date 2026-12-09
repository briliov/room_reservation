"""SQLAlchemy model for meeting room reservations."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import Base, CommonMixin


class Reservation(CommonMixin, Base):
    """Database model representing a meeting room reservation."""

    from_reserve: Mapped[datetime] = mapped_column(DateTime)
    to_reserve: Mapped[datetime] = mapped_column(DateTime)
    meetingroom_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('meetingroom.id'),
    )
    user_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey('user.id'),
        nullable=True,
    )

    def __repr__(self) -> str:
        """Return a human-readable string representation of the booking."""
        return f'Reserved from {self.from_reserve} to {self.to_reserve}'
