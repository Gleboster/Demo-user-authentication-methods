from typing import Annotated

from fastapi import Depends, Header, HTTPException, status

from basic_auth.src.core.dto import UserDTO
from basic_auth.src.services import AuthService

from .db import AuthDalDep, UserDalDep


def get_auth_service(
    auth_dal: AuthDalDep,
    user_dal: UserDalDep,
) -> AuthService:
    return AuthService(auth_dal, user_dal)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


async def get_current_user(
    auth_service: AuthServiceDep,
    username: Annotated[str | None, Header()] = None,
    password: Annotated[str | None, Header()] = None,
) -> UserDTO:
    if username is None or password is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username or password header missing",
        )

    return await auth_service.authenticate_user(
        username=username,
        password=password,
    )


CurrentUserDep = Annotated[UserDTO, Depends(get_current_user)]