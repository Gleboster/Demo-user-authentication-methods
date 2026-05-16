from fastapi import HTTPException, status

from ..core.dto import UserDTO
from ..core.mappers import user_orm2dto
from ..core.security import Hasher
from ..infrastructure.db.dals import AuthDal, UserDal

_INVALID_CREDENTIALS_EXCEPTION = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid credentials",
    headers={"WWW-Authenticate": "Basic"},
)

_CONFLICT_USERNAME_REGISTERED = HTTPException(
    status_code=status.HTTP_409_CONFLICT,
    detail="Username already registered",
)

class AuthService:
    def __init__(self, auth_dal: AuthDal, user_dal: UserDal) -> None:
        self.auth_dal = auth_dal
        self.user_dal = user_dal

    async def register(self, username: str, bio: str | None, password: str) -> UserDTO:
        user = await self.user_dal.get_user_by_name(username)

        if user is not None:
            raise _CONFLICT_USERNAME_REGISTERED

        user = await self.user_dal.create_user(
            name=username,
            bio=bio,
            password_hash=Hasher.hash_password(password),
        )

        return user_orm2dto(user)

    async def authenticate_user(self, username: str, password: str) -> UserDTO:
        user = await self.user_dal.get_user_by_name(username)

        if user is None:
            raise _INVALID_CREDENTIALS_EXCEPTION

        hashed_password = await self.auth_dal.get_password_hash_by_user(user.id)

        if not Hasher.verify_password(password, hashed_password):
            raise _INVALID_CREDENTIALS_EXCEPTION

        return user_orm2dto(user)

    async def unregister(self, user: UserDTO) -> None:
        await self.user_dal.delete_user(user.id)
