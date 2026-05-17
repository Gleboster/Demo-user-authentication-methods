from datetime import datetime, timedelta, timezone
from uuid import UUID

import jwt

from jwt_access_refresh_auth.src.core.configs.auth_config import auth_settings

class JWTService:

    @classmethod
    def create_access_token(cls, user_id: UUID) -> str:
        expire = (
            datetime.now(timezone.utc) +
            timedelta(seconds=auth_settings.ACCESS_TOKEN_TTL)
        )

        payload = {
            "sub" : user_id,
            "exp" : expire,
            "type" : "access"
        }

        return jwt.encode(
            payload=payload,
            key=auth_settings.JWT_SECRET_KEY,
            algorithm=auth_settings.JWT_ALGORITHM
        )

    @classmethod
    def decode_token(cls, token: str) -> dict:
        return jwt.decode(
            jwt=token,
            key=auth_settings.JWT_SECRET_KEY,
            algorithm=auth_settings.JWT_ALGORITHM
        )
