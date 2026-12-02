from ..core.db import AsyncSessionLocal
from ..models.meeting_room import MeetingRoom
from ..schemas.meeting_room import MeetingRoomCreate


async def create_meeting_room(new_room: MeetingRoomCreate) -> MeetingRoom:
    new_room_data = new_room.model_dump()
    db_room = MeetingRoom(**new_room_data)

    async with AsyncSessionLocal() as session:
        session.add(db_room)
        await session.commit()

    return db_room
