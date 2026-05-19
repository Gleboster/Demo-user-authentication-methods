from ..dto import UserDto
from jwt_access_refresh_auth.src.infrastructure.db import UserOrm


def user_orm2dto(orm: UserOrm) -> UserDto:
    return UserDto(
        id=orm.id,
        username=orm.name,
        bio=orm.bio,
    )
