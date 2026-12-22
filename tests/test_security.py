import pytest

from clients.hh_client import HHClient
from data.test_data import LONG_QUERY_WITH_EMOJI, SQLI_PAYLOAD, XSS_PAYLOAD
from models.suggests import SuggestResponse

import allure

pytestmark = [
    allure.epic("HH Public API"),
    allure.feature("Security & Boundary"),
    allure.parent_suite("HH API Tests"),
    allure.suite("Security & Boundary"),
]

@pytest.mark.security
def test_tc_sec_01_xss_in_suggests(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests(XSS_PAYLOAD)

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    SuggestResponse.model_validate(response.json())


@pytest.mark.security
def test_tc_sec_02_sqli_in_suggests(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests(SQLI_PAYLOAD)

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    SuggestResponse.model_validate(response.json())


@pytest.mark.security
def test_tc_sec_03_long_string_with_emoji(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests(LONG_QUERY_WITH_EMOJI)

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = SuggestResponse.model_validate(response.json())
    assert data.items == []
