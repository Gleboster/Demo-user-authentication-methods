from uuid import UUID

from pydantic import BaseModel

from basic_auth.src.api.v1.schemes.auth_basic_token import BasicLoginToken

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    user_id: UUID
    login_token: BasicLoginToken
