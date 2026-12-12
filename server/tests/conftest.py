
import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.core.config import settings
from app.core.database import connect_to_mongo, close_mongo_connection, get_database


@pytest.fixture(autouse=True)
async def setup_test_db():
    await connect_to_mongo(settings.TEST_DATABASE_NAME)
    db = get_database()
    yield db
    for collection_name in await db.list_collection_names():
        await db[collection_name].delete_many({})
    await close_mongo_connection()


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
