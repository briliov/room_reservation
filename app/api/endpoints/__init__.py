"""API endpoint routers package."""

from .meeting_room import router as meeting_room_router
from .reservation import router as reservation_router

__all__ = (
    'meeting_room_router',
    'reservation_router',
)
