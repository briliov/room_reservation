from typing import Sequence
from sqlalchemy import Result, select, ScalarResult
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.meeting_room import MeetingRoom
from ..schemas.meeting_room import MeetingRoomCreate


async def create_meeting_room(
    new_room: MeetingRoomCreate,
    session: AsyncSession,
) -> MeetingRoom:
    """Create a new meeting room record in the database."""
    new_room_data = new_room.model_dump()
    db_room = MeetingRoom(**new_room_data)
    session.add(db_room)
    await session.commit()
    return db_room


async def get_room_id_by_name(
    room_name: str,
    session: AsyncSession,
) -> int | None:
    """Return a meeting room ID by its name if it exists."""
    db_room_id = await session.execute(
        select(MeetingRoom.id).where(MeetingRoom.name == room_name)
    )
    db_room_id = db_room_id.scalars().first()
    return db_room_id


async def read_all_rooms_from_db(
    session: AsyncSession,
) -> list[MeetingRoom]:
    result: Result = await session.execute(select(MeetingRoom))
    all_meeting_rooms: list[MeetingRoom] = list(result.scalars().all())
    if not all_meeting_rooms:
        raise ValueError("There aren't meeting rooms.")
    return all_meeting_rooms
