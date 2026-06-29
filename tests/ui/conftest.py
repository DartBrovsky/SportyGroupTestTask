from collections.abc import Generator
from typing import Any

import pytest
from assertpy import assert_that
from core.api.clients.betting_api_client import BettingAPIClient
from core.api.models.balance import ResetBalanceResponse
from core.config import Settings, get_settings
from core.ui.browser.browser_factory import BrowserFactory
from core.ui.pages.stake_page import StakePage
from selenium.webdriver.chrome.webdriver import WebDriver


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture
def api_client(settings: Settings) -> Generator[BettingAPIClient, Any, None]:
    client = BettingAPIClient(settings=settings)
    try:
        yield client
    finally:
        client.close()


@pytest.fixture
def reset_balance(api_client: BettingAPIClient) -> ResetBalanceResponse:
    response = api_client.reset_balance()
    assert_that(response.status_code).described_as(
        f"POST /api/reset-balance should return 200 before UI test setup. Response: {response.text}"
    ).is_equal_to(200)

    return ResetBalanceResponse.model_validate(response.body)


@pytest.fixture
def driver(settings: Settings) -> Generator[WebDriver, Any, None]:
    browser = BrowserFactory.create_driver(settings)
    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def stake_page(
    driver: WebDriver,
    settings: Settings,
    reset_balance: ResetBalanceResponse,
) -> StakePage:
    page = StakePage(
        driver=driver,
        base_url=settings.base_url,
        timeout_seconds=settings.timeout_seconds,
    )
    page.open_for_user(settings.user_id)
    return page
