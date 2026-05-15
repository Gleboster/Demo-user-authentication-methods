from ..dto import SessionDTO
from session_based_auth.src.infrastructure.db import SessionOrm


def session_orm2dto(orm: SessionOrm) -> SessionDTO:
    return SessionDTO(
        token = orm.token,
        user_id = orm.user_id
    )