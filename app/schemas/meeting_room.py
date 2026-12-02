from pydantic import BaseModel, Field, field_validator


class MeetingRoomCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = None

    @field_validator('name')
    @classmethod
    def name_cant_be_blank(cls, value: str) -> str:
        """Prohibits a name consisting only of spaces."""
        if not value.strip():
            raise ValueError(
                'The name of the meeting room cannot be empty or contain spaces!'
            )
        return value.strip()
