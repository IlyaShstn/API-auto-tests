import pytest

from clients.hh_client import HHClient
from models.suggests import SuggestResponse

import allure

pytestmark = [
    allure.epic("HH Public API"),
    allure.feature("Suggests"),
    allure.parent_suite("HH API Tests"),
    allure.suite("Suggests"),
]

@pytest.mark.suggests
def test_tc_sug_01_skill_set_latin(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests("Python")

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = SuggestResponse.model_validate(response.json())
    assert any("python" in item.text.lower() for item in data.items)


@pytest.mark.suggests
def test_tc_sug_02_skill_set_short_prefix(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests("QA")

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    SuggestResponse.model_validate(response.json())


@pytest.mark.suggests
def test_tc_sug_03_positions_cyrillic(hh_client: HHClient) -> None:
    response = hh_client.get_position_suggests("Тестировщик")

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = SuggestResponse.model_validate(response.json())
    assert len(data.items) > 0
    assert any("тестировщик" in item.text.lower() for item in data.items)


@pytest.mark.suggests
def test_tc_sug_04_areas_consistency(hh_client: HHClient) -> None:
    suggest_response = hh_client.get_area_suggests("Моск")
    assert suggest_response.status_code == 200
    assert "application/json" in suggest_response.headers.get("content-type", "")

    suggests = SuggestResponse.model_validate(suggest_response.json())
    moscow_item = next((item for item in suggests.items if item.text == "Москва"), None)
    assert moscow_item is not None

    areas_response = hh_client.get_areas()
    assert areas_response.status_code == 200

    def find_area_id(areas: list[dict], target_id: str) -> bool:
        for area in areas:
            if area["id"] == target_id:
                return True
            if area.get("areas") and find_area_id(area["areas"], target_id):
                return True
        return False

    assert find_area_id(areas_response.json(), moscow_item.id)


@pytest.mark.suggests
def test_tc_sug_05_companies(hh_client: HHClient) -> None:
    response = hh_client.get_company_suggests("Яндекс")

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = SuggestResponse.model_validate(response.json())
    assert len(data.items) > 0
