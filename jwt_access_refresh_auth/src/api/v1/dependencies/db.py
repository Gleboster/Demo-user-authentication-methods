from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from jwt_access_refresh_auth.src.infrastructure.db import async_session_factory


async def get_async_session() -> AsyncSession:
    async with async_session_factory() as session:
        yield session
        await session.commit()


AsyncSessionDep = Annotated[AsyncSession, Depends(get_async_session)]

# Add entity-specific DAL dependencies below, e.g.:
# def get_example_dal(session: AsyncSessionDep) -> ExampleDal:
#     return ExampleDal(session)
# ExampleDalDep = Annotated[ExampleDal, Depends(get_example_dal)]
