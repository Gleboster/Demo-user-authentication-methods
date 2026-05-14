from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from src.infrastructure.db.connections.config import db_settings

async_engine = create_async_engine(db_settings.get_async_url(), echo=True)

async_session_factory = async_sessionmaker(
    bind=async_engine,
    autoflush=False,
    expire_on_commit=False,
)

