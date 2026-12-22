import pytest

from clients.hh_client import HHClient
from models.errors import ErrorResponse


@pytest.mark.methods
def test_post_dictionaries_not_allowed(hh_client: HHClient) -> None:
    response = hh_client.post_dictionaries()

    assert response.status_code == 405
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "method_not_allowed"


@pytest.mark.methods
def test_delete_dictionaries_not_allowed(hh_client: HHClient) -> None:
    response = hh_client.delete_dictionaries()

    assert response.status_code == 405
    assert "application/json" in response.headers.get("content-type", "")

    error = ErrorResponse.model_validate(response.json())
    assert error.errors[0].type == "method_not_allowed"


@pytest.mark.methods
def test_head_dictionaries(hh_client: HHClient) -> None:
    response = hh_client.head_dictionaries()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")
    assert response.content == b""
