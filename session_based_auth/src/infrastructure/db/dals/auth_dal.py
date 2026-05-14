from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from ..models import SessionOrm


class AuthDal:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_password_hash_by_user(self, user_id: UUID) -> str:
        pass

    async def create_session(self, user_id: UUID) -> SessionOrm:
        pass

    async def get_session_by_token(self, token: UUID) -> SessionOrm | None:
        pass

    async def delete_session_by_token(self, token: UUID) -> None:
        pass

    async def delete_sessions_by_user(self, user_id: UUID) -> None:
        pass
