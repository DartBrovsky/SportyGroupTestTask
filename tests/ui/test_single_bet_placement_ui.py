from decimal import ROUND_HALF_UP, Decimal

import pytest
from assertpy import assert_that
from core.api.models.bet import Selection
from core.logger import get_logger
from core.ui.pages.stake_page import StakePage

logger = get_logger(__name__)


@pytest.mark.ui
@pytest.mark.smoke
def test_user_can_place_single_bet_successfully(stake_page: StakePage) -> None:
    """Chosen because this is the critical revenue flow through the real browser.
    That is the main function and business requirement. If player will be not able
    to make bet - core feature is not ready."""

    stake = Decimal("10.00")
    initial_balance = stake_page.get_balance()

    selected_bet = stake_page.select_first_upcoming_outcome(Selection.HOME)
    expected_payout = (stake * selected_bet.odds).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    stake_page.fill_stake(stake)

    assert_that(stake_page.get_total_stake()).described_as(
        "Bet slip total stake should match the entered stake amount"
    ).is_equal_to(stake)
    assert_that(stake_page.get_potential_payout()).described_as(
        "Bet slip potential payout should equal stake multiplied by selected odds"
    ).is_equal_to(expected_payout)
    assert_that(stake_page.is_place_bet_enabled()).described_as(
        "Place Bet button should be enabled for a valid stake and selected outcome"
    ).is_true()

    stake_page.place_bet()
    receipt = stake_page.wait_for_success_receipt()
    logger.info("Successful bet receipt: %s", receipt)

    assert_that(receipt.bet_id).described_as(
        "Success receipt should contain generated bet id"
    ).is_not_empty()
    assert_that(receipt.match_label).described_as(
        "Success receipt match label should contain selected home team"
    ).contains(selected_bet.home_team)
    assert_that(receipt.match_label).described_as(
        "Success receipt match label should contain selected away team"
    ).contains(selected_bet.away_team)
    assert_that(receipt.stake).described_as(
        "Success receipt stake should match submitted stake"
    ).is_equal_to(stake)
    assert_that(receipt.odds).described_as(
        "Success receipt odds should match selected odds at placement time"
    ).is_equal_to(selected_bet.odds)
    assert_that(receipt.payout).described_as(
        "Success receipt payout should match calculated potential payout"
    ).is_equal_to(expected_payout)

    stake_page.close_receipt()

    assert_that(stake_page.get_balance()).described_as(
        "Header balance should be reduced by the submitted stake after successful placement"
    ).is_equal_to(initial_balance - stake)
