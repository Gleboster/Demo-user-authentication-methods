from sqlalchemy.ext.asyncio import AsyncSession

from src.infrastructure.db.connections import async_session_factory


async def get_async_session() -> AsyncSession:
    async with async_session_factory() as session:
        yield session

