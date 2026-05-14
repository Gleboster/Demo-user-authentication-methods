from basic_auth.src.core.dto import UserDTO
from basic_auth.src.infrastructure.db import UserOrm


def user_orm2dto(user_orm: UserOrm) -> UserDTO:
    return UserDTO(
        id=user_orm.id,
        username=user_orm.name,
        bio=user_orm.bio,
    )
