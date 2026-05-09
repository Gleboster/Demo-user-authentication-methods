from typing import Annotated

from fastapi import Body, Header, Depends

from src_basic_auth.api.v1.schemes.auth_login_schemes import BasicLoginToken

def get_basic_login_token(
        login = Header(),
        password = Header()
) -> BasicLoginToken:
    return BasicLoginToken(login=login, password=password)

BasicLoginTokenHeader = Annotated[BasicLoginToken, Depends(get_basic_login_token)]

