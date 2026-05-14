from typing import Annotated

from fastapi import Depends, Header
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from basic_auth import UserOrm
from basic_auth.src.core.security import Coder
from .db import AuthDalDep, UserDalDep
from basic_auth.src.services import AuthService
from ..schemes.auth_basic_token import BasicAuthCredentials


def get_auth_service(
    auth_dal: AuthDalDep,
    user_dal: UserDalDep
):
    return AuthService(auth_dal, user_dal)

AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]

security = HTTPBasic()

def get_basic_auth_credentials(
    creds: HTTPBasicCredentials = Depends(security),
):
    return BasicAuthCredentials(
        username=creds.username,
        password=creds.password,
    )

BasicAuthCredentialsDep = Annotated[BasicAuthCredentials, Depends(get_basic_auth_credentials)]


async def get_current_user(
        auth_service: AuthServiceDep,
        auth_credentials: BasicAuthCredentialsDep
) -> UserOrm:
    return await auth_service.authenticate_user(
        auth_credentials.username,
        auth_credentials.password
    )

CurrentUserDep = Annotated[UserOrm, Depends(get_current_user)]
