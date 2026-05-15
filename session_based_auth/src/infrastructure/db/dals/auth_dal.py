from uuid import UUID

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from .. import UserOrm
from ..models import SessionOrm


class AuthDal:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_password_hash_by_user(self, user_id: UUID) -> str | None:
        stmt = (
            select(UserOrm.password_hash)
            .where(UserOrm.id == user_id)
        )

        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def create_session(self, user_id: UUID) -> SessionOrm:
        session_orm = SessionOrm(user_id=user_id)
        self.session.add(session_orm)
        await self.session.flush()
        return session_orm

    async def get_session_by_token(self, token: UUID) -> SessionOrm | None:
        return await self.session.get(
            SessionOrm,
            token,
        )

    async def delete_session_by_token(self, token: UUID) -> None:
        stmt = (
            delete(SessionOrm)
            .where(SessionOrm.token == token)
        )
        await self.session.execute(stmt)

    async def delete_sessions_by_user(self, user_id: UUID) -> None:
        stmt = (
            delete(SessionOrm)
            .where(SessionOrm.user_id == user_id)
        )
        await self.session.execute(stmt)