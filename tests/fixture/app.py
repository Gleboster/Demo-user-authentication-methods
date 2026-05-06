"""
FastAPI application fixtures for tests.

Provides HTTP client and dependency override fixtures.
"""

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from src._bootstrap.main import app
from src.api.v1.dependencies.db import get_async_session


@pytest_asyncio.fixture
async def http_client() -> AsyncClient:
    """
    AsyncClient wired to the FastAPI app via ASGI transport.
    Each test gets a fresh client instance.
    """
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        yield client


@pytest.fixture(autouse=True)
def override_get_async_session(test_session_factory):
    """
    Automatically overrides FastAPI's get_async_session dependency.
    Applied to all tests via autouse=True.
    Ensures tests use the test database instead of production.
    """
    async def _get_test_session():
        async with test_session_factory() as session:
            yield session
    
    app.dependency_overrides[get_async_session] = _get_test_session
    yield
    app.dependency_overrides.clear()
