import os
import sys

import pytest
from httpx import AsyncClient

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import main as main_module
import database.database_client as database_client
from main import app


class DummyDatabase:
    async def init_pool(self) -> None:
        return None

    async def close_pool(self) -> None:
        return None


@pytest.fixture(autouse=True)
def disable_db(monkeypatch):
    dummy = DummyDatabase()
    monkeypatch.setattr(database_client, "get_db", lambda: dummy)
    monkeypatch.setattr(main_module, "get_db", lambda: dummy)
    yield


@pytest.fixture
async def client():
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        yield ac
