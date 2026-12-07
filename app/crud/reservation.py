"""CRUD operations for meeting room reservations."""

from datetime import datetime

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
        return []


reservation_crud: CRUDReservation = CRUDReservation(Reservation)
