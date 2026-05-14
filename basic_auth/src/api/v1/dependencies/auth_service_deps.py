from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from basic_auth.src.core.security import Coder
from basic_auth.src.infrastructure.db.models import UserOrm
from basic_auth.src.services import AuthService

from ..schemes import BasicAuthCredentials
from .db import AuthDalDep, UserDalDep


def get_auth_service(
    auth_dal: AuthDalDep,
    user_dal: UserDalDep,
) -> AuthService:
    return AuthService(auth_dal, user_dal)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]

security = HTTPBasic()


def get_basic_auth_credentials(
    creds: HTTPBasicCredentials = Depends(security),
) -> BasicAuthCredentials:
    return BasicAuthCredentials(
        username=creds.username,
        password=creds.password,
    )


BasicAuthCredentialsDep = Annotated[
    BasicAuthCredentials, Depends(get_basic_auth_credentials)
]


async def get_current_user(
    auth_service: AuthServiceDep,
    auth_credentials: BasicAuthCredentialsDep,
) -> UserOrm:
    return await auth_service.authenticate_user(
        auth_credentials.username,
        auth_credentials.password,
    )


CurrentUserDep = Annotated[UserOrm, Depends(get_current_user)]
