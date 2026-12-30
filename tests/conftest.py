from collections.abc import Generator
import os

import pytest

from clients.hh_client import HHClient
from config import BASE_URL, DEFAULT_HEADERS, TIMEOUT


@pytest.fixture(scope="session")
def hh_client() -> Generator[HHClient, None, None]:
    client = HHClient(
        base_url=os.getenv("BASE_URL") or BASE_URL or "https://api.hh.ru",
        headers=DEFAULT_HEADERS,
        timeout=TIMEOUT,
    )
    yield client
    client.close()

