import pytest

from clients.hh_client import HHClient
from models.errors import ErrorResponse

import allure

pytestmark = [
    allure.epic("HH Public API"),
    allure.feature("HTTP Methods"),
    allure.parent_suite("HH API Tests"),
    allure.suite("HTTP Methods"),
]

@pytest.mark.methods
def test_tc_mth_01_post_dictionaries_not_allowed(hh_client: HHClient) -> None:
    response = hh_client.post_dictionaries()

    assert response.status_code == 405
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "method_not_allowed"


@pytest.mark.methods
def test_tc_mth_02_delete_metro_not_allowed(hh_client: HHClient) -> None:
    response = hh_client.delete_metro(1)

    assert response.status_code == 405
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "method_not_allowed"


@pytest.mark.methods
def test_tc_mth_03_head_dictionaries(hh_client: HHClient) -> None:
    response = hh_client.head_dictionaries()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")
    assert response.content == b""
