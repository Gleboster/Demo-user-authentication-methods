from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models import UserPasswordOrm


class AuthDal:
    def __init__(self,
                 session: AsyncSession):
        self.session = session

    async def get_password_hash_by_user(self,
                                   user_id: UUID
    ) -> str:
        stmt = (
            select(UserPasswordOrm)
            .where(UserPasswordOrm.user_id == user_id)
        )

        result = await self.session.execute(stmt)
        return result.scalar_one_or_none().password_hash