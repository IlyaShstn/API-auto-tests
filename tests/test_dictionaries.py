import pytest

from clients.hh_client import HHClient
from models.dictionaries import Area, DictionaryItem


@pytest.mark.dictionaries
def test_get_dictionaries(hh_client: HHClient) -> None:
    response = hh_client.get_dictionaries()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert isinstance(data, dict)
    assert len(data) > 0
    assert "resume_access_type" in data

    for item in data["resume_access_type"]:
        DictionaryItem.model_validate(item)


@pytest.mark.dictionaries
def test_get_areas(hh_client: HHClient) -> None:
    response = hh_client.get_areas()

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    for root_area in data:
        area = Area.model_validate(root_area)
        assert area.parent_id is None
