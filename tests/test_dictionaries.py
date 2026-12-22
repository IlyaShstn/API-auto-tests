import pytest

from clients.hh_client import HHClient
from models.dictionaries import (
    Area,
    CurrencyItem,
    DictionaryItem,
    IndustryItem,
    MetroResponse,
    ProfessionalRolesResponse,
)

import allure

pytestmark = [
    allure.epic("HH Public API"),
    allure.feature("Dictionaries"),
    allure.parent_suite("HH API Tests"),
    allure.suite("Dictionaries"),
]

@pytest.mark.dictionaries
def test_tc_dict_01_get_dictionaries(hh_client: HHClient) -> None:
    response = hh_client.get_dictionaries()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()

    # currency использует code вместо id
    assert "currency" in data and len(data["currency"]) > 0
    codes = set()
    for item in data["currency"]:
        parsed = CurrencyItem.model_validate(item)
        assert parsed.code not in codes
        codes.add(parsed.code)

    for key in ("experience", "schedule", "employment"):
        assert key in data and len(data[key]) > 0
        ids = set()
        for item in data[key]:
            parsed = DictionaryItem.model_validate(item)
            assert parsed.id not in ids
            ids.add(parsed.id)

@pytest.mark.dictionaries
def test_tc_dict_02_get_areas(hh_client: HHClient) -> None:
    response = hh_client.get_areas()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    for root_area in data:
        area = Area.model_validate(root_area)
        assert area.parent_id is None


@pytest.mark.dictionaries
def test_tc_dict_03_get_industries(hh_client: HHClient) -> None:
    response = hh_client.get_industries()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    for item in data:
        IndustryItem.model_validate(item)


@pytest.mark.dictionaries
def test_tc_dict_04_get_professional_roles(hh_client: HHClient) -> None:
    response = hh_client.get_professional_roles()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    ProfessionalRolesResponse.model_validate(response.json())


@pytest.mark.dictionaries
def test_tc_dict_05_get_languages(hh_client: HHClient) -> None:
    response = hh_client.get_languages()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    for item in data:
        DictionaryItem.model_validate(item)


@pytest.mark.dictionaries
def test_tc_dict_06_get_metro_moscow(hh_client: HHClient) -> None:
    response = hh_client.get_metro(1)

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    metro = MetroResponse.model_validate(response.json())
    assert metro.id == "1"
    assert len(metro.lines) > 0
