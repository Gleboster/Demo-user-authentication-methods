from typing import Annotated

from fastapi import APIRouter, Body, status

from ...schemes import (
    LoginRequest,
    LoginResponse,
    MeResponse,
    ProtectedDataResponse,
    PublicDataResponse,
    RegisterRequest,
    RegisterResponse,
)
from ..dependencies import (
    AuthServiceDep,
    CurrentUserDep,
    SessionIdDep,
    UserServiceDep,
)

auth_router = APIRouter(
    prefix="/session_based_auth",
    tags=["session auth 🍪📇"],
)

# Общие responses-словари
_401_UNAUTHORIZED_sessions = {status.HTTP_401_UNAUTHORIZED: {"description": "Invalid or expired session"}}
_401_UNAUTHORIZED_creds = {status.HTTP_401_UNAUTHORIZED: {"description": "Invalid credentials"}}
_409_CONFLICT = {status.HTTP_409_CONFLICT: {"description": "Username already registered"}}

@auth_router.get(
    "/public",
    response_model=PublicDataResponse,
    status_code=status.HTTP_200_OK,
)
async def get_public_data() -> PublicDataResponse:
    return PublicDataResponse()

@auth_router.post(
    "/users",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
    responses=_409_CONFLICT,
)
async def register(
    request: Annotated[RegisterRequest, Body()],
    user_service: UserServiceDep,
) -> RegisterResponse:
    user = await user_service.register(
        username=request.username,
        bio=request.bio,
        password=request.password,
    )
    return RegisterResponse(user_id=user.id)


@auth_router.post(
    "/sessions",
    response_model=LoginResponse,
    status_code=status.HTTP_201_CREATED,
    responses=_401_UNAUTHORIZED_creds,
)
async def login(
    request: Annotated[LoginRequest, Body()],
    auth_service: AuthServiceDep,
) -> LoginResponse:
    session = await auth_service.login(
        username=request.username,
        password=request.password,
    )
    return LoginResponse(session_id=session.token)


@auth_router.get(
    "/protected",
    response_model=ProtectedDataResponse,
    status_code=status.HTTP_200_OK,
    responses=_401_UNAUTHORIZED_sessions,
)
async def get_protected_data(
    _: CurrentUserDep,
) -> ProtectedDataResponse:
    return ProtectedDataResponse()


@auth_router.get(
    "/users/me",
    response_model=MeResponse,
    status_code=status.HTTP_200_OK,
    responses=_401_UNAUTHORIZED_sessions,
)
async def get_me(
    current_user: CurrentUserDep,
) -> MeResponse:
    return MeResponse(
        user_id=current_user.id,
        username=current_user.username,
        bio=current_user.bio,
    )


@auth_router.delete(
    "/sessions/me",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def logout(
    session_id: SessionIdDep,
    auth_service: AuthServiceDep,
) -> None:
    await auth_service.logout(session_id)


@auth_router.delete(
    "/users/me",
    status_code=status.HTTP_204_NO_CONTENT,
    responses=_401_UNAUTHORIZED_sessions,
)
async def unregister(
    current_user: CurrentUserDep,
    user_service: UserServiceDep,
) -> None:
    await user_service.unregister(current_user)