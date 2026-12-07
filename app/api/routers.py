"""Main API router combining all application endpoint routers."""

from fastapi import APIRouter

from app.api.endpoints import meeting_room, reservation

main_router = APIRouter()
main_router.include_router(meeting_room.router)
main_router.include_router(reservation.router)
