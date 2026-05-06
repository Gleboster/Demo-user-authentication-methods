"""
Root conftest — imports all fixtures from fixture modules.

Fixtures are organized by purpose:
  tests/fixture/database.py  — DB engine, sessionmaker, session fixtures
  tests/fixture/app.py       — FastAPI app, HTTP client, dependency overrides
  tests/unit/conftest.py     — Mock DAL fixtures for unit tests
  tests/api/v1/conftest.py   — Integration test fixtures (users, chats, messages)
"""

# Import all fixtures to make them available to pytest
pytest_plugins = [
    "tests.fixture.database",
    "tests.fixture.app",
]
