from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from basic_auth.src.infrastructure.db.models import UserOrm
from basic_auth.src.services import AuthService

from .db import AuthDalDep, UserDalDep

security = HTTPBasic()


def get_auth_service(
    auth_dal: AuthDalDep,
    user_dal: UserDalDep,
) -> AuthService:
    return AuthService(auth_dal, user_dal)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


async def get_current_user(
    auth_service: AuthServiceDep,
    creds: HTTPBasicCredentials = Depends(security),
) -> UserOrm:
    return await auth_service.authenticate_user(
        username=creds.username,
        password=creds.password,
    )


CurrentUserDep = Annotated[UserOrm, Depends(get_current_user)]
