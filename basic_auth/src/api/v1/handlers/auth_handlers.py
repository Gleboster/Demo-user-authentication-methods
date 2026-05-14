from typing import Annotated

from fastapi import APIRouter, Body

from ..dependencies import AuthServiceDep, CurrentUserDep
from ..schemes import (
    MeResponse,
    ProtectedDataResponse,
    PublicDataResponse,
    RegisterRequest,
    RegisterResponse,
)

auth_router = APIRouter(prefix="/basic_auth", tags=["basic auth 🔓🧾"])

_401 = {401: {"description": "Invalid credentials"}}
_409 = {409: {"description": "Username already registered"}}


@auth_router.get(
    "/public",
    response_model=PublicDataResponse,
    status_code=200,
)
async def get_public_data() -> PublicDataResponse:
    return PublicDataResponse()


@auth_router.post(
    "/users",
    response_model=RegisterResponse,
    status_code=201,
    responses=_409,
)
async def register(
    register_request: Annotated[RegisterRequest, Body()],
    auth_service: AuthServiceDep,
) -> RegisterResponse:
    user = await auth_service.register(
        username=register_request.username,
        bio=register_request.bio,
        password=register_request.password,
    )
    return RegisterResponse(user_id=user.id)


@auth_router.get(
    "/protected",
    response_model=ProtectedDataResponse,
    status_code=200,
    responses=_401,
)
async def get_protected_data(_: CurrentUserDep) -> ProtectedDataResponse:
    return ProtectedDataResponse()


@auth_router.get(
    "/users/me",
    response_model=MeResponse,
    status_code=200,
    responses=_401,
)
async def get_me(current_user: CurrentUserDep) -> MeResponse:
    return MeResponse(
        user_id=current_user.id,
        username=current_user.username,
        bio=current_user.bio,
    )


@auth_router.delete(
    "/users/me",
    status_code=204,
    responses=_401,
)
async def unregister(
    current_user: CurrentUserDep,
    auth_service: AuthServiceDep,
) -> None:
    await auth_service.unregister(current_user)
