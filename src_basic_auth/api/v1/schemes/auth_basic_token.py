from pydantic import Base64Str, BaseModel


class BasicLoginToken(BaseModel):
    login: Base64Str
    password: Base64Str