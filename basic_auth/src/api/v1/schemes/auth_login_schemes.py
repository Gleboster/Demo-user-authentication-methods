from uuid import UUID

from pydantic import BaseModel, ConfigDict

from .auth_basic_token import BasicAuthCredentials


class LoginRequest(BaseModel):
    username: str
    password: str


class LoginResponse(BaseModel):
    user_id: UUID
    login_token: BasicAuthCredentials

    model_config = ConfigDict(from_attributes=True)
