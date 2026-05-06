import uuid
from datetime import datetime, timedelta, timezone

import pytest
import pytest_asyncio


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


# async def _insert_entity(session_factory, entity_values) -> dict:
#     return {"id": "123"}

# async def _delete_entity(session_factory, entity_id: uuid.UUID) -> None:
#     return


# @pytest_asyncio.fixture
# async def test_fixture_entity(test_session_factory):
#     user = await _insert_entity(
#         test_session_factory
#     )
#     yield user
#     await _delete_entity()

