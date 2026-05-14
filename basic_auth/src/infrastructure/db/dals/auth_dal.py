from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models import UserPasswordOrm


class AuthDal:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_password_hash_by_user(self, user_id: UUID) -> str:
        stmt = select(UserPasswordOrm.password_hash).where(
            UserPasswordOrm.user_id == user_id
        )
        result = await self.session.execute(stmt)
        return result.scalar_one()
