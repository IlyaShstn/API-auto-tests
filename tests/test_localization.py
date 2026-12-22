import pytest

from clients.hh_client import HHClient
from data.test_data import LOCALE_EN, LOCALE_INVALID, LOCALE_RU
from models.errors import ErrorResponse

import allure

pytestmark = [
    allure.epic("HH Public API"),
    allure.feature("Localization"),
    allure.parent_suite("HH API Tests"),
    allure.suite("Localization"),
]


@pytest.mark.localization
def test_tc_loc_01_dictionaries_locale_en(hh_client: HHClient) -> None:
    response = hh_client.get_dictionaries(params={"locale": LOCALE_EN})

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert "experience" in data
    assert any(item["name"].isascii() for item in data["experience"])


@pytest.mark.localization
def test_tc_loc_02_dictionaries_locale_ru(hh_client: HHClient) -> None:
    response = hh_client.get_dictionaries(params={"locale": LOCALE_RU})

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert "experience" in data
    assert len(data["experience"]) > 0


@pytest.mark.localization
def test_tc_loc_03_dictionaries_locale_invalid(hh_client: HHClient) -> None:
    response = hh_client.get_dictionaries(params={"locale": LOCALE_INVALID})

    assert response.status_code == 400
    assert "application/json" in response.headers.get("content-type", "")

    ErrorResponse.model_validate(response.json())
