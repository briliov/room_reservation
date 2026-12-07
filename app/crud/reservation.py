"""CRUD operations for meeting room reservations."""

from datetime import datetime

from sqlalchemy import and_, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.reservation import Reservation
from .base import CRUDBase


class CRUDReservation(CRUDBase[Reservation]):
    """CRUD operations for the Reservation model."""

    model: type[Reservation]

    async def get_reservations_at_the_same_time(
        *,
        from_reserve: datetime,
        to_reserve: datetime,
        meetingroom_id: int,
        reservation_id: int | None = None,
        session: AsyncSession,
    ) -> list[Reservation]:
        """Return reservations overlapping with the given time range and room."""

        statement = select(Reservation).where(
            Reservation.meetingroom_id == meetingroom_id,
            and_(
                from_reserve <= Reservation.to_reserve,
                to_reserve >= Reservation.from_reserve,
            ),
        )
        if reservation_id is not None:
            statement = statement.where(Reservation.id != reservation_id)
        reservations = await session.execute(statement)
        reservations = reservations.scalars().all()
        return list(reservations)


reservation_crud: CRUDReservation = CRUDReservation(Reservation)
