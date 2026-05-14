from uuid import UUID

from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from basic_auth import UserPasswordOrm
from ..models import UserOrm


class UserDal:
    def __init__(self,
                 session: AsyncSession):
        self.session = session

    async def create_user(self,
                          name: str,
                          password_hash: str,
                          bio: str | None = None
    ) -> UserOrm:
        user = UserOrm(name=name, bio=bio)

        self.session.add(user)
        await self.session.flush()

        user_password = UserPasswordOrm(password_hash=password_hash, user_id=user.id)
        self.session.add(user_password)

        await self.session.flush()

        return user

    async def get_user_by_name(self,
                               name: str
    ) -> UserOrm | None:
        stmt = (
            select(UserOrm)
            .where(UserOrm.name == name)
        )

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def delete_user(self,
                          user_id: UUID
    ) -> None:
        await self.session.execute(
            delete(UserOrm)
            .where(UserOrm.id == user_id)
        )