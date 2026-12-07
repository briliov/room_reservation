"""API endpoints for managing room reservations."""

from fastapi import APIRouter

from ...api.validators import (
    check_meeting_room_exists,
    check_reservation_intersections,
)
from ...crud import reservation_crud
from ...models.reservation import Reservation
from ...schemas.reservation import ReservationCreate, ReservationDB
from ..dependencies import SessionDep

router = APIRouter()


@router.post('/', response_model=ReservationDB)
async def create_reservation(
    reservation: ReservationCreate,
    session: SessionDep,
) -> Reservation:
    """Create a new meeting room reservation after validating room and time."""
    await check_meeting_room_exists(
        meeting_room_id=reservation.meetingroom_id, session=session
    )
    await check_reservation_intersections(
        **reservation.model_dump(), session=session
    )
    new_reservation = await reservation_crud.create(
        obj_in=reservation, session=session
    )
    return new_reservation
