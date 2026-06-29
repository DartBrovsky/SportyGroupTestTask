from decimal import Decimal

import pytest
from assertpy import assert_that
from core.api.clients.betting_api_client import BettingAPIClient
from core.api.models.bet import Selection
from core.api.models.match import Match
from core.logger import get_logger
from jsonschema import validate

from tests.api.schema_loader import load_json_schema

logger = get_logger(__name__)

INVALID_STAKE_BOUNDARY_CASES = [
    pytest.param(
        Decimal("0.99"),
        "below minimum",
        "1.00",
        id="stake-below-minimum",
    ),
    pytest.param(
        Decimal("100.01"),
        "above maximum",
        "100.00",
        id="stake-above-maximum",
    ),
]


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.usefixtures("reset_balance")
@pytest.mark.parametrize(
    ("stake", "boundary_label", "expected_limit"),
    INVALID_STAKE_BOUNDARY_CASES,
)
def test_api_rejects_stake_outside_allowed_range(
    api_client: BettingAPIClient,
    available_match: Match,
    stake: Decimal,
    boundary_label: str,
    expected_limit: str,
) -> None:
    """Chosen because stake validation protects a direct money-impacting business rule.
    So if user will be able to bet lower or higher than the stake limitation it can cause
    errors and wrong behavior."""

    invalid_payload = {
        "matchId": available_match.id,
        "selection": Selection.HOME.value,
        "stake": float(stake),
    }

    response = api_client.post("/api/place-bet", json=invalid_payload)
    logger.info("Stake %s validation response: %s", boundary_label, response.body)

    assert_that(response.status_code).described_as(
        f"API should reject stake {boundary_label} ({stake}) with HTTP 422. "
        f"Response: {response.text}"
    ).is_equal_to(422)

    assert_that(response.body).described_as(
        "Validation error response body should be a JSON object"
    ).is_instance_of(dict)
    validate(instance=response.body, schema=load_json_schema("validation_error_schema"))

    response_message = str(response.body.get("message", "")).lower()
    assert_that(response_message).described_as(
        "Validation message should mention the invalid stake field"
    ).contains("stake")
    assert_that(response_message).described_as(
        f"Validation message should explain the expected stake limit {expected_limit}"
    ).contains(expected_limit)
