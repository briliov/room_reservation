from fastapi.encoders import jsonable_encoder
from sqlalchemy import Result, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.meeting_room import MeetingRoom
from ..schemas.meeting_room import MeetingRoomCreate, MeetingRoomUpdate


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
    return db_room_id.scalars().first()


async def read_all_rooms_from_db(
    session: AsyncSession,
) -> list[MeetingRoom]:
    """Return a list of all meeting rooms from the database."""
    result: Result = await session.execute(select(MeetingRoom))
    return list(result.scalars().all())


async def get_meeting_room_by_id(
    room_id: int,
    session: AsyncSession,
) -> None | MeetingRoom:
    """Return a meeting room object by its ID if it exists."""
    return await session.get(MeetingRoom, room_id)


async def update_meeting_room(
    db_room: MeetingRoom,
    room_in: MeetingRoomUpdate,
    session: AsyncSession,
) -> MeetingRoom:
    """Update an existing meeting room record in the database."""
    obj_data = jsonable_encoder(db_room)
    update_data = room_in.model_dump(exclude_unset=True)
    for field in obj_data:
        if field in update_data:
            setattr(db_room, field, update_data[field])
    session.add(db_room)
    await session.commit()
    return db_room


async def delete_meeting_room(
    db_room: MeetingRoom,
    session: AsyncSession,
) -> MeetingRoom:
    """Delete a meeting room record from the database."""
    await session.delete(db_room)
    await session.commit()
    return db_room
