import httpx
import pytest
from httpx import AsyncClient

from reproductions.main import app


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_hello_world():
    async with AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as ac:
        response = await ac.get("/123")
    assert response.status_code == 200
    assert response.json() == {"thing_id": 123}
