from uuid import UUID

from pydantic import BaseModel


class PublicDataResponse(BaseModel):
    message: str = "This is public data. No authentication required."


class ProtectedDataResponse(BaseModel):
    message: str = "This is protected data. You are authenticated."


class MeResponse(BaseModel):
    user_id: UUID
    username: str
    bio: str | None = None
