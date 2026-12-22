import pytest

from clients.hh_client import HHClient
from data.test_data import (
    EMPTY_OR_WHITESPACE_QUERIES,
    LONG_QUERY_WITH_EMOJI,
    VALID_SKILL_QUERIES,
)
from models.suggests import SuggestResponse


@pytest.mark.suggests
@pytest.mark.parametrize("query", VALID_SKILL_QUERIES)
def test_skill_suggests_valid(hh_client: HHClient, query: str) -> None:
    response = hh_client.get_skill_suggests(text=query)

    assert response.status_code == 200
    assert "application/json" in response.headers.get("content-type", "")

    data = SuggestResponse.model_validate(response.json())
    assert len(data.items) > 0


@pytest.mark.suggests
@pytest.mark.parametrize("query", EMPTY_OR_WHITESPACE_QUERIES)
def test_skill_suggests_empty(hh_client: HHClient, query: str) -> None:
    response = hh_client.get_skill_suggests(text=query)

    assert response.status_code in (200, 400)
    assert "application/json" in response.headers.get("content-type", "")


@pytest.mark.suggests
def test_skill_suggests_long_string_with_emoji(hh_client: HHClient) -> None:
    response = hh_client.get_skill_suggests(text=LONG_QUERY_WITH_EMOJI)

    # API не должно падать с 500
    assert response.status_code < 500
    assert "application/json" in response.headers.get("content-type", "")
