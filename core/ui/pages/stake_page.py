import re
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

from core.api.models.bet import Selection
from core.ui.elements.page_element import PageElement
from core.ui.pages.abstract_base_page import AbstractBasePage


@dataclass(frozen=True)
class SelectedBetDetails:
    match_id: str
    selection: Selection
    home_team: str
    away_team: str
    odds: Decimal


@dataclass(frozen=True)
class ReceiptDetails:
    bet_id: str
    match_label: str
    stake: Decimal
    odds: Decimal
    payout: Decimal
    placed_at: str


class StakePage(AbstractBasePage):
    """Page object for the single bet placement page."""

    MONEY_PATTERN = re.compile(r"-?\d+(?:[.,]\d{1,2})?")
    DECIMAL_PATTERN = re.compile(r"-?\d+(?:[.,]\d+)?")

    def __init__(self, driver: WebDriver, base_url: str, timeout_seconds: int = 10) -> None:
        super().__init__(driver, base_url, timeout_seconds)
        self.app_shell = PageElement.id("app-shell", "application shell")
        self.header_balance = PageElement.id("header-balance", "header balance")
        self.match_list = PageElement.id("match-list", "match list")
        self.match_list_loading = PageElement.id("match-list-loading", "match list loading")
        self.match_cards = PageElement.xpath(
            "//div[@id='match-list']//div[contains(concat(' ', normalize-space(@class), ' '), "
            "' matchCard ')]",
            "match cards",
        )

        self.upcoming_match_cards = PageElement.xpath(
            "//div[@id='match-list']/div[.//div//span[text()='UPCOMING']]",
            "upcoming match cards",
        )

        self.bet_slip = PageElement.id("bet-slip", "bet slip")
        self.bet_slip_count = PageElement.id("bet-slip-count", "bet slip count")
        self.bet_slip_balance = PageElement.id("bet-slip-balance", "bet slip balance")
        self.bet_slip_remove_all = PageElement.id("bet-slip-remove-all", "remove all bets")
        self.bet_slip_selection_remove = PageElement.id(
            "bet-slip-selection-remove", "remove selected bet"
        )

        self.bet_selection_card = PageElement.css(".betSelectionCard", "selected bet card")
        self.bet_selection_teams = PageElement.css(".betSelectionTeams", "selected bet teams")
        self.bet_selection_market = PageElement.css(".betSelectionMarket", "selected bet market")
        self.bet_selection_odds = PageElement.css(".betSelectionOdds", "selected bet odds")
        self.stake_input = PageElement.id("bet-slip-stake-input", "stake input")
        self.total_stake = PageElement.id("bet-slip-total-stake", "total stake")
        self.potential_payout = PageElement.id("bet-slip-potential-payout", "potential payout")
        self.place_bet_button = PageElement.id("bet-slip-place-bet", "place bet button")

        self.success_modal = PageElement.id("modal-success", "success receipt modal")
        self.success_bet_id = PageElement.id("modal-success-bet-id", "success modal bet id")
        self.success_match = PageElement.id("modal-success-match", "success modal match")
        self.success_stake = PageElement.id("modal-success-stake", "success modal stake")
        self.success_odds = PageElement.id("modal-success-odds", "success modal odds")
        self.success_payout = PageElement.id("modal-success-payout", "success modal payout")
        self.success_placed_at = PageElement.id(
            "modal-success-placed-at", "success modal placed at"
        )
        self.success_close = PageElement.id("modal-success-close", "success modal close")

    def open_for_user(self, user_id: str) -> None:
        self.open(params={"user-id": user_id})
        self.wait_until_visible(self.app_shell)

    def is_loaded(self) -> bool:
        return self.is_visible(self.app_shell) and self.is_visible(self.match_list)

    def wait_until_matches_loaded(self) -> None:
        self.wait_for_absence_or_ignore(self.match_list_loading)
        self.wait_until_visible(self.match_list)

        self.wait.until(lambda _: len(self.find_all(self.match_cards)) > 0)

    def select_first_upcoming_outcome(self, selection: Selection) -> SelectedBetDetails:
        self.wait_until_matches_loaded()

        upcoming_match_card = self.find_all(self.upcoming_match_cards).__getitem__(0)

        self.scroll_to(upcoming_match_card)

        selected_match_home_bet_button = self._find_home_bet_button(upcoming_match_card)

        details = self._extract_match_card_details(
            upcoming_match_card,
            selected_match_home_bet_button,
            selection
        )

        selected_match_home_bet_button.click()
        self.wait_until_text_present(self.bet_slip_count, "1")
        self.wait_until_visible(self.bet_selection_card)

        return details

    def get_selected_match_details(self) -> dict[str, str | Decimal]:
        self.wait_until_visible(self.bet_selection_card)

        return {
            "teams": self.get_text(self.bet_selection_teams),
            "market": self.get_text(self.bet_selection_market),
            "odds": self._parse_decimal(self.get_text(self.bet_selection_odds)),
        }

    def get_selected_odds(self) -> Decimal:
        return self._parse_decimal(self.get_text(self.bet_selection_odds))

    def fill_stake(self, stake: Decimal) -> None:
        self.clear_and_type(self.stake_input, self._format_money(stake))

    def get_total_stake(self) -> Decimal:
        return self._parse_money(self.get_text(self.total_stake))

    def get_potential_payout(self) -> Decimal:
        return self._parse_money(self.get_text(self.potential_payout))

    def is_place_bet_enabled(self) -> bool:
        return self.place_bet_button.is_enabled(self.driver)

    def place_bet(self) -> None:
        self.safe_click(self.place_bet_button)

    def wait_for_success_receipt(self) -> ReceiptDetails:
        self.wait_until_visible(self.success_modal)
        return self.get_receipt_details()

    def get_receipt_details(self) -> ReceiptDetails:
        self.wait_until_visible(self.success_modal)
        return ReceiptDetails(
            bet_id=self.get_text(self.success_bet_id),
            match_label=self.get_text(self.success_match),
            stake=self._parse_money(self.get_text(self.success_stake)),
            odds=self._parse_decimal(self.get_text(self.success_odds)),
            payout=self._parse_money(self.get_text(self.success_payout)),
            placed_at=self.get_text(self.success_placed_at),
        )

    def close_receipt(self) -> None:
        self.safe_click(self.success_close)
        self.wait_until_invisible(self.success_modal)

    def get_balance(self) -> Decimal:
        return self._parse_money(self.get_text(self.header_balance))

    def _find_home_bet_button(self, match_card: WebElement) -> WebElement:
        return match_card.find_element(
            By.XPATH,".//button[./span[@class='oddsButtonLabel' and text()='1']]",
        )

    def _extract_match_card_details(
        self,
        match_card: WebElement,
        outcome_button: WebElement,
        selection: Selection,
    ) -> SelectedBetDetails:
        team_names = [
            element.text.strip()
            for element in match_card.find_elements(By.CSS_SELECTOR, ".teamName")
            if element.text.strip()
        ]
        if len(team_names) < 2:
            raise ValueError("Could not extract home and away teams from match card")

        match_id = match_card.get_attribute("id").removeprefix("match-card-")
        odds_value = outcome_button.find_element(By.CSS_SELECTOR, ".oddsButtonValue").text
        odds = self._parse_decimal(odds_value)

        return SelectedBetDetails(
            match_id=match_id,
            selection=selection,
            home_team=team_names[0],
            away_team=team_names[1],
            odds=odds,
        )

    def _parse_money(self, value: str) -> Decimal:
        match = self.MONEY_PATTERN.search(value.replace(",", "."))
        if not match:
            raise ValueError(f"Could not parse money value from text: {value}")
        return Decimal(match.group(0)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

    def _parse_decimal(self, value: str) -> Decimal:
        match = self.DECIMAL_PATTERN.search(value.replace(",", "."))
        if not match:
            raise ValueError(f"Could not parse decimal value from text: {value}")
        return Decimal(match.group(0))

    def _format_money(self, value: Decimal) -> str:
        return str(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
