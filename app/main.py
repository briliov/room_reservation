"""Main entry point for the FastAPI application."""

from fastapi import FastAPI

from .api.routers import main_router
from .core.config import settings

# Initialize FastAPI application with title and description from settings
app = FastAPI(title=settings.app_title, description=settings.app_description)
app.include_router(main_router)
