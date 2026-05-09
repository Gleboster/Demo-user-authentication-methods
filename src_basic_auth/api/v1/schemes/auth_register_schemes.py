from uuid import UUID

from pydantic import BaseModel

from src_basic_auth.api.v1.schemes.auth_basic_token import BasicLoginToken


class RegisterRequest(BaseModel):
    login: str
    password: str

class RegisterResponse(BaseModel):
    user_id: UUID
    login_token: BasicLoginToken