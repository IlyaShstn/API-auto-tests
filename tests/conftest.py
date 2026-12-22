from collections.abc import Generator
import pytest

from clients.hh_client import HHClient
from config import BASE_URL, DEFAULT_HEADERS, TIMEOUT


@pytest.fixture(scope="session")
def hh_client() -> Generator[HHClient, None, None]:
    client = HHClient(
        base_url=BASE_URL,
        headers=DEFAULT_HEADERS,
        timeout=TIMEOUT,
    )
    yield client
    client.close()
