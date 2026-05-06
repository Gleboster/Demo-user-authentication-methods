"""
Database fixtures for tests.

Provides async engine, sessionmaker, and session fixtures with proper lifecycle management.
"""
import subprocess

import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
)

from src.infrastructure.db.connections.config import db_settings

@pytest_asyncio.fixture(scope="session")
async def test_db_url() -> str:
    import os

    env = os.environ.copy()
    env["DB_NAME"] += "_test"
    db_settings.NAME += "_test"

    return db_settings.get_async_url()

@pytest_asyncio.fixture(scope="session")
async def test_db_engine(test_db_url: str) -> AsyncEngine:
    """
    Creates async engine for test database.
    Scope=session — one engine for entire test run.
    Automatically disposes connections on teardown.
    """

    engine = create_async_engine(
        test_db_url,
        echo=False,
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
    )

    yield engine

    # Cleanup: close all connections
    await engine.dispose()

@pytest_asyncio.fixture(scope="session")
async def test_bd_alembic_revision(test_db_engine: AsyncEngine):

    # Run migrations
    result = subprocess.run(
        ["alembic", "upgrade", "head"],
        capture_output=True,
        text=True
    )

    yield


@pytest.fixture(scope="session")
def test_session_factory(test_db_engine: AsyncEngine, test_bd_alembic_revision):
    """
    Creates sessionmaker for tests.
    Scope=session — reused across all tests.
    Returns a factory, not a session instance.
    """
    return async_sessionmaker(
        bind=test_db_engine,
        class_=AsyncSession,
        autoflush=False,
        expire_on_commit=False,
    )


@pytest_asyncio.fixture
async def db_session(test_session_factory):
    """
    Creates a new database session for each test.
    Scope=function (default) — isolation between tests.
    Automatically closes session on teardown.
    """
    async with test_session_factory() as session:
        yield session
        # Session is automatically closed when exiting context
