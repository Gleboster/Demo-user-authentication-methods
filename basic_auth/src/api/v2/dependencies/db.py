from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from basic_auth.src.infrastructure.db import async_session_factory
from basic_auth.src.infrastructure.db.dals import AuthDal, UserDal


async def get_async_session() -> AsyncSession:
    async with async_session_factory() as session:
        yield session
        await session.commit()


AsyncSessionDep = Annotated[AsyncSession, Depends(get_async_session)]


def get_auth_dal(async_session: AsyncSessionDep) -> AuthDal:
    return AuthDal(async_session)


def get_user_dal(async_session: AsyncSessionDep) -> UserDal:
    return UserDal(async_session)


AuthDalDep = Annotated[AuthDal, Depends(get_auth_dal)]
UserDalDep = Annotated[UserDal, Depends(get_user_dal)]
