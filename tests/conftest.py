from httpx import AsyncClient, ASGITransport
import pytest

from agent_app.main import app


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
def vcr_config():
    return {"ignore_localhost": True, "filter_headers": ["Authorization"]}


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(base_url="http://testserver", transport=transport) as _client:
        yield _client
