from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class SessionDTO:
    token: UUID
    user_id: UUID
