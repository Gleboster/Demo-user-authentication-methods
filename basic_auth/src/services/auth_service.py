from fastapi import HTTPException
from starlette import status

from ..core.security import Hasher
from ..infrastructure.db.dals import AuthDal, UserDal
from ..infrastructure.db.models import UserOrm

_INVALID_CREDENTIALS_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid credentials",
    headers={"WWW-Authenticate": "Basic"},
)


class AuthService:
    def __init__(self, auth_dal: AuthDal, user_dal: UserDal):
        self.auth_dal = auth_dal
        self.user_dal = user_dal

    async def register(self, username: str, bio: str | None, password: str) -> UserOrm:
        user = await self.user_dal.get_user_by_name(username)

        if user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username already registered",
            )

        user = await self.user_dal.create_user(
            name=username,
            bio=bio,
            password_hash=Hasher.hash_password(password),
        )

        return user

    async def authenticate_user(self, username: str, password: str) -> UserOrm:
        user = await self.user_dal.get_user_by_name(username)

        # Намеренно не раскрываем, что именно неверно — имя или пароль
        if user is None:
            raise _INVALID_CREDENTIALS_EXCEPTION

        hashed_password = await self.auth_dal.get_password_hash_by_user(user.id)

        if not Hasher.verify_password(password, hashed_password):
            raise _INVALID_CREDENTIALS_EXCEPTION

        return user

    async def unregister(self, user: UserOrm) -> None:
        await self.user_dal.delete_user(user.id)
