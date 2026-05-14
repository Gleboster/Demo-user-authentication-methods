from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Body, Header, HTTPException, status

from ...schemes import (
    LoginRequest,
    LoginResponse,
    MeResponse,
    ProtectedDataResponse,
    PublicDataResponse,
    RegisterRequest,
    RegisterResponse,
)

auth_router = APIRouter(
    prefix="/session_based_auth",
    tags=["session auth 🍪📇"],
)

# Общие responses-словари
_401_UNAUTHORIZED_sessions = {status.HTTP_401_UNAUTHORIZED: {"description": "Invalid or expired session"}}
_401_UNAUTHORIZED_creds = {status.HTTP_401_UNAUTHORIZED: {"description": "Invalid credentials"}}
_409_CONFLICT = {status.HTTP_409_CONFLICT: {"description": "Username already registered"}}

SessionIdHeader = Annotated[UUID, Header(alias="X-Session-ID")]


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
) -> RegisterResponse:
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)

@auth_router.post(
    "/sessions",
    response_model=LoginResponse,
    status_code=status.HTTP_201_CREATED,
    responses=_401_UNAUTHORIZED_creds,
)
async def login(
    request: Annotated[LoginRequest, Body()],
) -> LoginResponse:
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)

@auth_router.get(
    "/protected",
    response_model=ProtectedDataResponse,
    status_code=status.HTTP_200_OK,
    responses=_401_UNAUTHORIZED_sessions,
)
async def get_protected_data(
    session_id: SessionIdHeader,
) -> ProtectedDataResponse:
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@auth_router.get(
    "/users/me",
    response_model=MeResponse,
    status_code=status.HTTP_200_OK,
    responses=_401_UNAUTHORIZED_sessions,
)
async def get_me(
    session_id: SessionIdHeader,
) -> MeResponse:
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)

@auth_router.delete(
    "/sessions/me",
    status_code=status.HTTP_204_NO_CONTENT,
    responses=_401_UNAUTHORIZED_sessions,
)
async def logout(
    session_id: SessionIdHeader,
) -> None:
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


@auth_router.delete(
    "/users/me",
    status_code=status.HTTP_204_NO_CONTENT,
    responses=_401_UNAUTHORIZED_sessions,
)
async def unregister(
    session_id: SessionIdHeader,
) -> None:
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED)


