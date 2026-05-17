from datetime import datetime, timedelta, timezone
from uuid import UUID

from .jwt_config import jwt_settings

class JWTService:

    @classmethod
    def create_access_token(cls, user_id: UUID) -> str:
        pass

    @classmethod
    def decode_token(cls, token: str) -> dict:
        pass
