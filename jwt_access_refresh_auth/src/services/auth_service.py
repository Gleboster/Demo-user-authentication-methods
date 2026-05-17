from uuid import UUID

from fastapi import HTTPException, status

from ..core.dto import UserDTO
from ..core.mappers import user_orm2dto
from ..core.security import Hasher, JWTService
from ..infrastructure.db.dals import AuthDal, UserDal

_INVALID_CREDENTIALS_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid credentials",
)

_INVALID_TOKEN_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid or expired token",
)


class AuthService:
    def __init__(self, auth_dal: AuthDal, user_dal: UserDal) -> None:
        self.auth_dal = auth_dal
        self.user_dal = user_dal

    async def login(self, username: str, password: str) -> tuple[str, str]:
        user_orm = await self.user_dal.get_user_by_name(username)
        if user_orm is None:
            raise _INVALID_CREDENTIALS_EXCEPTION

        if not Hasher.verify_password(password, user_orm.password_hash):
            raise _INVALID_CREDENTIALS_EXCEPTION

        refresh_token_orm = await self.auth_dal.create_refresh_token(user_orm.id)
        access_token = JWTService.create_access_token(user_orm.id)
        refresh_token = str(refresh_token_orm.token)

        return access_token, refresh_token

    async def refresh(self, old_token: UUID) -> tuple[str, str]:
        old_refresh_token = await self.auth_dal.get_refresh_token_by_token(old_token)

        if old_refresh_token is None or old_refresh_token.

        pass

    async def logout(self, refresh_token: str) -> None:
        pass

    async def authenticate(self, token: str) -> UserDTO:
        pass
