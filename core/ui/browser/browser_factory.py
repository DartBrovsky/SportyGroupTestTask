from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.webdriver import WebDriver

from core.config import Settings


class BrowserFactory:
    """Create Selenium WebDriver instances from framework settings."""

    DEFAULT_WINDOW_WIDTH = 1920
    DEFAULT_WINDOW_HEIGHT = 1080

    @classmethod
    def create_driver(cls, settings: Settings) -> WebDriver:
        if settings.browser != "chrome":
            raise ValueError(f"Unsupported browser: {settings.browser}")

        options = cls._build_chrome_options(settings)
        driver = webdriver.Chrome(options=options)
        driver.set_page_load_timeout(settings.timeout_seconds)
        driver.set_script_timeout(settings.timeout_seconds)
        driver.set_window_size(cls.DEFAULT_WINDOW_WIDTH, cls.DEFAULT_WINDOW_HEIGHT)

        return driver

    @classmethod
    def _build_chrome_options(cls, settings: Settings) -> Options:
        options = Options()

        if settings.headless:
            options.add_argument("--headless=new")

        options.add_argument(
            f"--window-size={cls.DEFAULT_WINDOW_WIDTH},{cls.DEFAULT_WINDOW_HEIGHT}"
        )
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-notifications")
        options.add_argument("--lang=en-US")

        return options
