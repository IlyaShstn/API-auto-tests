import pytest

from clients.hh_client import HHClient
import pytest

from clients.hh_client import HHClient
from models.errors import ErrorResponse


@pytest.mark.negative
def test_tc_neg_01_skill_suggests_empty_text(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests("")

    assert response.status_code == 400
    assert "application/json" in response.headers.get("content-type", "")

    ErrorResponse.model_validate(response.json())


@pytest.mark.negative
def test_tc_neg_02_skill_suggests_missing_text(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests(None)

    assert response.status_code == 400
    assert "application/json" in response.headers.get("content-type", "")

    ErrorResponse.model_validate(response.json())


@pytest.mark.negative
def test_tc_neg_03_metro_not_found(hh_client: HHClient) -> None:
    response = hh_client.get_metro(999999)

    assert response.status_code == 404
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "not_found"


@pytest.mark.negative
def test_tc_neg_04_vacancies_forbidden(hh_client: HHClient) -> None:
    response = hh_client.get_vacancies(params={"per_page": 1})

    assert response.status_code == 403
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "forbidden"

import allure

pytestmark = [
    allure.epic("HH Public API"),
    allure.feature("Negative Cases"),
    allure.parent_suite("HH API Tests"),
    allure.suite("Negative Cases"),
]

@pytest.mark.negative
def test_tc_neg_05_employers_forbidden(hh_client: HHClient) -> None:
    response = hh_client.get_employers(params={"text": "Яндекс", "per_page": 10})

    assert response.status_code == 403
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "forbidden"
