from uuid import UUID

from pydantic import BaseModel


class RegisterRequest(BaseModel):
    username: str
    bio: str | None = None
    password: str


class RegisterResponse(BaseModel):
    user_id: UUID
