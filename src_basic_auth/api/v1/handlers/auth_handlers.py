from typing import Annotated

from fastapi import APIRouter, Body

from src_basic_auth.api.v1.dependencies.basic_login_token_header import BasicLoginTokenHeader
from src_basic_auth.api.v1.schemes.auth_login_schemes import LoginResponse, LoginRequest
from src_basic_auth.api.v1.schemes.auth_register_schemes import RegisterRequest, RegisterResponse
from src_basic_auth.api.v1.schemes.result_schemes import ResultsData

router = APIRouter(prefix="/basic_auth", tags=["basic auth 🔓🧾"])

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


@router.get("/data",
            response_model=ResultsData,
            status_code=200,
            responses={
                401: {"description": "credentials are incorrect"}
            }
)
async def get_data(
        basic_login_token: BasicLoginTokenHeader
        #Dep auth_service -> dep auth_dal
) -> ResultsData:
    # if not basic_login_token in bd
    # exception go out

    # return data
    return ResultsData(status="unsupported")