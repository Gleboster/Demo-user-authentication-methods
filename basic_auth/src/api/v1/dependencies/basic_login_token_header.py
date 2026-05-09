from typing import Annotated

from fastapi import Header, Depends

from basic_auth.src.api.v1.schemes.auth_login_schemes import BasicLoginToken

def get_basic_login_token(
        username = Header(),
        password = Header()
) -> BasicLoginToken:
    return BasicLoginToken(username=username, password=password)

BasicLoginTokenHeader = Annotated[BasicLoginToken, Depends(get_basic_login_token)]

