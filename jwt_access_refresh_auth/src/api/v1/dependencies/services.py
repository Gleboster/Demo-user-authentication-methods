from fastapi import Depends

from jwt_access_refresh_auth.src.services import AuthService, UserService
from .db import AuthDalDep, UserDalDep

async def get_auth_service(auth_dal: AuthDalDep, user_dal: UserDalDep):
    return AuthService(auth_dal, user_dal)

AuthServiceDep = [AuthService, Depends(get_auth_service)]

async def get_user_service(auth_dal: AuthDalDep, user_dal: UserDalDep):
    return AuthService(auth_dal, user_dal)

UserServiceDep = [UserService, Depends(get_user_service)]