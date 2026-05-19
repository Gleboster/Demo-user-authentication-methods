from datetime import datetime, timezone, timedelta

from ..dto import AccessTokenDto

def access_token_dict2dto(token: dict):
    return AccessTokenDto(
        user_id=token
    )

def access_token_dto2dict(token_dto: AccessTokenDto):
    sub = str(token_dto.user_id)
    expire = (
            datetime.now(timezone.utc) +
            timedelta(seconds=token_dto.expired_seconds)
    )
    type = AccessTokenDto.type

    return {
        "sub" : sub,
        "exp" : expire,
        "type": type
    }