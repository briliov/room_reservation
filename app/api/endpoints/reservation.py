"""API endpoints for managing room reservations."""

from fastapi import APIRouter

from ...api.validators import (
    check_meeting_room_exists,
    check_reservation_before_edit,
    check_reservation_intersections,
)
from ...crud import reservation_crud
from ...models.reservation import Reservation
from ...schemas.reservation import (
    ReservationCreate,
    ReservationDB,
    ReservationUpdate,
)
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


@router.get(
    '/',
    response_model=list[ReservationDB],
    response_model_exclude_none=True,
)
async def get_all_reservations(
    session: SessionDep,
):
    """Return a list of all existing reservations."""
    return await reservation_crud.get_multi(session=session)


@router.delete(
    '/{reservation_id}',
    response_model=ReservationDB,
    response_model_exclude_none=True,
)
async def delete_reservation(
    reservation_id: int,
    session: SessionDep,
):
    """Delete an existing reservation by ID."""
    reservation = await check_reservation_before_edit(reservation_id, session)
    reservation = await reservation_crud.remove(reservation, session)
    return reservation


@router.patch('/{reservation_id}', response_model=ReservationDB)
async def update_reservation(
    reservation_id: int,
    obj_in: ReservationUpdate,
    session: SessionDep,
):
    reservation = await check_reservation_before_edit(reservation_id, session)
    await check_reservation_intersections(
        **obj_in.model_dump(),
        reservation_id=reservation_id,
        meetingroom_id=reservation.meetingroom_id,
        session=session,
    )
    reservation = await reservation_crud.update(
        db_obj=reservation,
        obj_in=obj_in,
        session=session,
    )
    return reservation
