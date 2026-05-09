from pydantic import Base64Str, BaseModel


class BasicLoginToken(BaseModel):
    username: Base64Str
    password: Base64Str