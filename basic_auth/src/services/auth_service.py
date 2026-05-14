from fastapi import HTTPException
from starlette import status

from basic_auth import UserOrm
from basic_auth.src.core.security import Hasher
from basic_auth.src.infrastructure.db.dals.auth_dal import AuthDal
from basic_auth.src.infrastructure.db.dals.user_dal import UserDal

class AuthService:
    def __init__(self,
                 auth_dal: AuthDal,
                 user_dal: UserDal):
        self.auth_dal = auth_dal
        self.user_dal = user_dal

    async def register(self,
                       username: str,
                       bio: str,
                       password: str
    ) -> dict:
        user = await self.user_dal.get_user_by_name(username)

        if user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail = {"description": "this username already registered"}
            )

        user = await self.user_dal.create_user(
            name=username,
            bio=bio,
            password_hash=Hasher.hash_password(password)
        )

        return {
            "user_id": user.id
        }

    async def authenticate_user(self,
                          username: str,
                          password: str
    ) -> UserOrm:

        user = await self.user_dal.get_user_by_name(username)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"description": "User with username not registered"}
            )

        hashed_password = await self.auth_dal.get_password_hash_by_user(user.id)

        if not Hasher.verify_password(password, hashed_password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"description": "password are incorrect"}
            )

        return user

    async def unregister(self,
                         user: UserOrm):
        await self.user_dal.delete_user(user.id)