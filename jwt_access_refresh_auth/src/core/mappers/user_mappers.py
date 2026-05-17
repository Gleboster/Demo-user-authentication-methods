from ..dto import UserDTO
from jwt_access_refresh_auth.src.infrastructure.db import UserOrm


def user_orm2dto(orm: UserOrm) -> UserDTO:
    return UserDTO(
        id=orm.id,
        username=orm.name,
        bio=orm.bio,
    )
