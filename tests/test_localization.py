import pytest

from clients.hh_client import HHClient
from models.errors import ErrorResponse


@pytest.mark.negative
def test_nonexistent_endpoint(hh_client: HHClient) -> None:
    response = hh_client.get("/nonexistent_endpoint_check")

    assert response.status_code == 404
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "not_found"


@pytest.mark.negative
def test_skill_suggests_without_text_param(hh_client: HHClient) -> None:
    response = hh_client.get("/suggests/skill_set")

    assert response.status_code == 400
    assert "application/json" in response.headers.get("content-type", "")

    ErrorResponse.model_validate(response.json())
