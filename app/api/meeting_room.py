from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..core.db import get_async_session
from ..crud.meeting_room import (
    create_meeting_room,
    delete_meeting_room,
    get_meeting_room_by_id,
    get_room_id_by_name,
    read_all_rooms_from_db,
    update_meeting_room,
)
from ..models.meeting_room import MeetingRoom
from ..schemas.meeting_room import (
    MeetingRoomCreate,
    MeetingRoomDB,
    MeetingRoomUpdate,
)

router = APIRouter(prefix='/meeting_rooms', tags=['Meeting Rooms'])

SessionDep = Annotated[AsyncSession, Depends(get_async_session)]


async def check_meeting_room_exists(
    meeting_room_id: int,
    session: AsyncSession,
) -> MeetingRoom:
    """Return a meeting room by ID or raise a 404 error if not found."""
    meeting_room = await get_meeting_room_by_id(meeting_room_id, session)
    if meeting_room is None:
        raise HTTPException(status_code=404, detail='Переговорка не найдена!')
    return meeting_room


async def check_name_duplicate(
    room_name: str,
    session: AsyncSession,
) -> None:
    """Check if a meeting room with the given name already exists."""
    room_id = await get_room_id_by_name(room_name, session)
    if room_id is not None:
        raise HTTPException(
            status_code=422,
            detail='Переговорка с таким именем уже существует!',
        )


@router.post(
    '/',
    response_model=MeetingRoomDB,
    response_model_exclude_none=True,
)
async def create_new_meeting_room(
    meeting_room: MeetingRoomCreate,
    session: SessionDep,
):
    """Create a new meeting room after checking name uniqueness."""
    await check_name_duplicate(meeting_room.name, session)
    new_room = await create_meeting_room(meeting_room, session)
    return new_room


@router.get(
    '/',
    response_model=list[MeetingRoomDB],
    response_model_exclude_none=True,
)
async def get_all_meeting_rooms(
    session: SessionDep,
):
    """Return a list of all existing meeting rooms."""
    return await read_all_rooms_from_db(session=session)


@router.patch(
    '/{meeting_room_id}',
    response_model=MeetingRoomDB,
    response_model_exclude_none=True,
)
async def partially_update_meeting_room(
    meeting_room_id: int,
    obj_in: MeetingRoomUpdate,
    session: SessionDep,
):
    """Partially update an existing meeting room by ID."""
    meeting_room = await check_meeting_room_exists(meeting_room_id, session)

    if obj_in.name is not None:
        await check_name_duplicate(obj_in.name, session)

    meeting_room = await update_meeting_room(meeting_room, obj_in, session)
    return meeting_room


@router.delete(
    '/{meeting_room_id}',
    response_model=MeetingRoomDB,
    response_model_exclude_none=True,
)
async def remove_meeting_room(
    meeting_room_id: int,
    session: SessionDep,
):
    """Delete an existing meeting room by ID."""
    meeting_room = await check_meeting_room_exists(meeting_room_id, session)
    meeting_room = await delete_meeting_room(meeting_room, session)
    return meeting_room
