"""Schemas for reservatioon."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ReservationBase(BaseModel):
    """Base schema for a reservation meeting room with common optional fields."""

    from_reserve: datetime
    to_reserve: datetime


class ReservationCreate(ReservationBase):
    """Schema for validating incoming data when reservation creating for a meeting room."""

    meetingroom_id: int


class ReservationUpdate(ReservationBase):
    """Schema for validating incoming data when reservation updating for a meeting room."""


class ReservationDB(ReservationBase):
    """Schema for serializing reservation meeting room data returned from the database."""

    id: int
    meetingroom_id: int

    model_config = ConfigDict(from_attributes=True)
