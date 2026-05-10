from typing import Annotated

from fastapi import APIRouter, Body

from basic_auth.src.api.v1.dependencies.basic_login_token_header import BasicLoginTokenHeader
from basic_auth.src.api.v1.schemes.auth_login_schemes import LoginResponse, LoginRequest
from basic_auth.src.api.v1.schemes.auth_logout_schemes import LogoutResponse
from basic_auth.src.api.v1.schemes.auth_register_schemes import RegisterRequest, RegisterResponse
from basic_auth.src.api.v1.schemes.result_schemes import ResultsData

router = APIRouter(prefix="/basic_auth", tags=["basic auth 🔓🧾"])

@router.get("/unauth_data",
            response_model=ResultsData,
            status_code=201)
async def get_unauth_data()-> ResultsData:
    pass

@router.post("/register",
             response_model=RegisterResponse,
             status_code=201,
             responses= {
                 409: {"description": "this login has already been registered"}
             }
)
async def register(
        register_request: Annotated[RegisterRequest, Body()],
        # Dep auth_service -> dep auth_dal
) -> RegisterResponse:
    #if login in bd
    # exception go out in login
    # return RegisterResponse(BasicLoginToken(security(password, login)))
    pass


@router.post("/login",
             response_model=LoginResponse,
             status_code=202,
             responses={
                 401: {"description": "password is incorrect"},
                 404: {"description": "user with login not registered"},
             }
)
async def login(
        login_request: Annotated[LoginRequest, Body()]
        #Dep auth_service -> dep auth_dal
) -> LoginResponse:
    #if login not in bd
    # exception 404
    # if login.password != password exception 401
    # return BasicLoginToken(security(password, login))
    pass


@router.get("/auth_data",
            response_model=ResultsData,
            status_code=200,
            responses={
                401: {"description": "credentials are incorrect"}
            }
)
async def get_auth_data(
        basic_login_token: BasicLoginTokenHeader
        #Dep current_user -> dep auth_dal
) -> ResultsData:
    # if not username in not in bd
    # exception go out

    # return data
    return ResultsData(status="unsupported")

@router.post("/logout",
             response_model=LogoutResponse,
             status_code=201,
             responses={
                 401: {"description": "credentials are incorrect"}
             }
)
async def logout(
        basic_login_token: BasicLoginTokenHeader,
        #Dep current_user -> dep auth_dal
) -> LogoutResponse:
    pass

@router.delete("/delete_account",
               status_code=201)
async def delete_account(
        basic_login_token: BasicLoginTokenHeader,
        # Dep current_user
):
    pass