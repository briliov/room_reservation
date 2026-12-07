"""CRUD operations for meeting room reservations."""

from datetime import datetime

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.reservation import Reservation
from .base import CRUDBase


class CRUDReservation(CRUDBase[Reservation]):
    """CRUD operations for the MeetingRoom model."""

    model: type[Reservation]

    async def get_reservations_at_the_same_time(
        self,
        from_reserve: datetime,
        to_reserve: datetime,
        meetingroom_id: int,
        session: AsyncSession,
    ) -> list[Reservation]:
        """Return reservations overlapping with the given time range and room."""

        reservations_at_the_same_time = await session.execute(
            select(self.model).where(
                self.model.meetingroom_id == meetingroom_id,
                and_(
                    self.model.from_reserve <= to_reserve,
                    self.model.to_reserve >= from_reserve,
                ),
            )
        )
        return list(reservations_at_the_same_time.scalars().all())


reservation_crud: CRUDReservation = CRUDReservation(Reservation)
