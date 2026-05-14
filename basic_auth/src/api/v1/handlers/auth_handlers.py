from typing import Annotated

from fastapi import APIRouter, Body

from basic_auth.src.api.v1.dependencies.auth_service_deps import AuthServiceDep, CurrentUserDep
from basic_auth.src.api.v1.schemes.auth_register_schemes import RegisterRequest, RegisterResponse
from basic_auth.src.api.v1.schemes.result_schemes import ResultsData

auth_router = APIRouter(prefix="/basic_auth", tags=["basic auth 🔓🧾"])

@auth_router.get("/data_without_auth",
                 response_model=ResultsData,
                 status_code=201)
async def get_data_without_auth()-> ResultsData:
    return ResultsData(success="success") # TODO нормально сделай чтобы у ResultsData структура была какая


@auth_router.post("/register",
                  response_model=RegisterResponse,
                  status_code=201,
                  responses={
                 401: {"description": "credentials are incorrect"},
                 404: {"description": "User with username not registered"}
             }
                  )
async def register(
        register_request: Annotated[RegisterRequest, Body()],
        auth_service: AuthServiceDep
) -> RegisterResponse:
    result = await auth_service.register(
        username=register_request.username,
        bio=register_request.bio,
        password=register_request.password
    )

    return RegisterResponse.model_validate(result)

@auth_router.get("/data_with_auth",
                 response_model=ResultsData,
                 status_code=200,
                 responses={
                401: {"description": "credentials are incorrect"},
                404: {"description": "User with username not registered"}
            }
                 )
async def get_data_with_auth(
        _: CurrentUserDep
) -> ResultsData:
    return ResultsData(success="success") # TODO нормально сделай чтобы у ResultsData структура была какая

@auth_router.get("/me",
                 response_model=ResultsData,
                 status_code=200,
                 responses={
                401: {"description": "credentials are incorrect"},
                404: {"description": "User with username not registered"}
            }
                 )
async def get_data_with_auth(
        current_user: CurrentUserDep
) -> ResultsData:
    return ResultsData(success="success", user_id=current_user.id) # TODO нормально сделай чтобы у ResultsData структура была какая

@auth_router.delete("/unregister",
                    status_code=201)
async def unregister(
        current_user: CurrentUserDep,
        auth_service: AuthServiceDep
):
    await auth_service.unregister(current_user)