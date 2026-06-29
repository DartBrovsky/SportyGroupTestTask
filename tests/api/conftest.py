from collections.abc import Generator
from typing import Any

import pytest
from assertpy import assert_that
from core.api.clients.betting_api_client import BettingAPIClient
from core.api.models.balance import ResetBalanceResponse
from core.api.models.match import Match, MatchesResponse
from core.config import Settings, get_settings


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture
def api_client(settings: Settings) -> Generator[BettingAPIClient, Any, None]:
    client = BettingAPIClient(settings=settings)\

    try:
        yield client
    finally:
        client.close()


@pytest.fixture
def available_match(api_client: BettingAPIClient) -> Match:
    response = api_client.get_matches()

    assert_that(response.status_code).described_as(
        f"GET /api/matches should return 200 before selecting test data. Response: {response.text}"
    ).is_equal_to(200)

    matches = MatchesResponse.model_validate(response.body)

    assert_that(matches.root).described_as(
        "GET /api/matches should return at least one match for API/UI test setup"
    ).is_not_empty()

    return matches[0]


@pytest.fixture
def reset_balance(api_client: BettingAPIClient) -> ResetBalanceResponse:
    response = api_client.reset_balance()

    assert_that(response.status_code).described_as(
        "POST /api/reset-balance should return 200 before test execution. "
        f"Response: {response.text}"
    ).is_equal_to(200)

    return ResetBalanceResponse.model_validate(response.body)
