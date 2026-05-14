from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class UserDTO:
    id: UUID
    username: str
    bio: str | None
