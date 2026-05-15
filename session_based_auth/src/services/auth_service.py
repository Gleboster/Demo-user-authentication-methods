from uuid import UUID

from fastapi import status, HTTPException

from ..core.dto import SessionDTO, UserDTO
from ..core.mappers import session_orm2dto, user_orm2dto
from ..core.security import Hasher
from ..infrastructure.db import AuthDal, UserDal, UserOrm, SessionOrm

_INVALID_CREDENTIALS_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid credentials"
)

_INVALID_SESSION_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid session"
)

class AuthService:
    """Логика аутентификации: управление сессиями и их валидация."""

    def __init__(self, auth_dal: AuthDal, user_dal: UserDal) -> None:
        self.auth_dal = auth_dal
        self.user_dal = user_dal

    async def login(self, username: str, password: str) -> SessionDTO:
        user_orm = await self.user_dal.get_user_by_name(username)
        if user_orm is None:
            raise _INVALID_CREDENTIALS_EXCEPTION

        if not Hasher.verify_password(password, user_orm.password_hash):
            raise _INVALID_CREDENTIALS_EXCEPTION

        session_orm = await self.auth_dal.create_session(user_orm.id)
        return session_orm2dto(session_orm)

    async def logout(self, token: UUID) -> None:
        await self.auth_dal.delete_session_by_token(token)

    async def authenticate_session(self, token: UUID) -> UserDTO:
        session_orm = await self.auth_dal.get_session_by_token(token)

        if session_orm is None:
            raise _INVALID_SESSION_EXCEPTION

        return user_orm2dto(session_orm.user)
