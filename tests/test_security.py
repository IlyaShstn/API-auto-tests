import pytest

from clients.hh_client import HHClient
from data.test_data import SECURITY_PAYLOADS


@pytest.mark.security
@pytest.mark.parametrize("payload", SECURITY_PAYLOADS)
def test_skill_suggests_security_payloads(hh_client: HHClient, payload: str) -> None:
    response = hh_client.get_skill_suggests(text=payload)

    assert response.status_code < 500
    assert "application/json" in response.headers.get("content-type", "")
    assert "syntax error" not in response.text.lower()
    assert "traceback" not in response.text.lower()
