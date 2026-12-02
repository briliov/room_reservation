"""Main entry point for the FastAPI application."""

from fastapi import FastAPI

from .api.meeting_room import router
from .core.config import settings

# Initialize FastAPI application with title and description from settings
app = FastAPI(title=settings.app_title, description=settings.app_description)
app.include_router(router)
