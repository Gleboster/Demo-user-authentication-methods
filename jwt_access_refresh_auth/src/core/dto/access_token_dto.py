from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class AccessTokenDto:
    user_id: UUID
    expired_seconds: int
    type: str
