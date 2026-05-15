from typing import Annotated
from uuid import UUID

from fastapi import Depends, Header
from session_based_auth.src.core.dto import UserDTO
from session_based_auth.src.services import AuthService, UserService

from .db import AuthDalDep, UserDalDep


SessionIdDep = Annotated[UUID, Header(alias="X-Session-ID")]


def get_auth_service(
    auth_dal: AuthDalDep,
    user_dal: UserDalDep,
) -> AuthService:
    return AuthService(auth_dal, user_dal)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


def get_user_service(
    auth_dal: AuthDalDep,
    user_dal: UserDalDep,
) -> UserService:
    return UserService(auth_dal, user_dal)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]


async def get_current_user(
    session_id: SessionIdDep,
    auth_service: AuthServiceDep,
) -> UserDTO:
    return await auth_service.authenticate_session(session_id)


CurrentUserDep = Annotated[UserDTO, Depends(get_current_user)]
