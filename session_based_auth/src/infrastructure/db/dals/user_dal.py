from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from ..models import UserOrm


class UserDal:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create_user(
        self,
        name: str,
        bio: str | None,
        password_hash: str,
    ) -> UserOrm:
        pass

    async def get_user_by_name(self, name: str) -> UserOrm | None:
        pass

    async def get_user_by_id(self, user_id: UUID) -> UserOrm | None:
        pass

    async def delete_user(self, user_id: UUID) -> None:
        pass
