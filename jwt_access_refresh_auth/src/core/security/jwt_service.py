from datetime import datetime, timedelta, timezone
from uuid import UUID

import jwt

from jwt_access_refresh_auth.src.core.configs.jwt_config import jwt_settings

class JWTService:

    @classmethod
    def create_access_token(cls, user_id: UUID) -> str:
        expire = (
            datetime.now(timezone.utc) +
            timedelta(seconds=jwt_settings.ACCESS_TTL)
        )

        payload = {
            "sub" : user_id,
            "exp" : expire,
            "type" : "access"
        }

        return jwt.encode(
            payload=payload,
            key=jwt_settings.SECRET_KEY,
            algorithm=jwt_settings.ALGORITHM
        )

    @classmethod
    def decode_token(cls, token: str) -> dict:
        return jwt.decode(
            jwt=token,
            key=jwt_settings.SECRET_KEY,
            algorithm=jwt_settings.ALGORITHM
        )
