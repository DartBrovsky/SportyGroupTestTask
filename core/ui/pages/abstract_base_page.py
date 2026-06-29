from urllib.parse import urlencode, urljoin

from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from core.ui.elements.page_element import PageElement


class AbstractBasePage:
    """Base page object with common navigation, wait, and element helpers."""

    def __init__(self, driver: WebDriver, base_url: str, timeout_seconds: int = 10) -> None:
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds
        self.wait = WebDriverWait(driver, timeout_seconds)

    def open(self, path: str = "", params: dict[str, str] | None = None) -> None:
        url = self._build_url(path, params)
        self.driver.get(url)

    def find(self, element: PageElement) -> WebElement:
        return element.find(self.driver)

    def find_all(self, element: PageElement) -> list[WebElement]:
        return element.find_all(self.driver)

    def wait_until_visible(self, element: PageElement) -> WebElement:
        return self.wait.until(ec.visibility_of_element_located(element.locator))

    def wait_until_clickable(self, element: PageElement) -> WebElement:
        return self.wait.until(ec.element_to_be_clickable(element.locator))

    def wait_until_present(self, element: PageElement) -> WebElement:
        return self.wait.until(ec.presence_of_element_located(element.locator))

    def wait_until_enabled(self, element: PageElement) -> bool | WebElement:
        return self.wait.until(
            lambda _: (
                found_element
                if (found_element := element.find(self.driver)).is_displayed()
                and found_element.is_enabled()
                else False
            )
        )

    def wait_until_text_present(self, element: PageElement, text: str) -> bool:
        return self.wait.until(ec.text_to_be_present_in_element(element.locator, text))

    def wait_until_invisible(self, element: PageElement) -> bool | WebElement:
        return self.wait.until(ec.invisibility_of_element_located(element.locator))

    def is_visible(self, element: PageElement) -> bool:
        return element.is_visible(self.driver)

    def get_text(self, element: PageElement) -> str:
        return self.wait_until_visible(element).text

    def scroll_to(self, target: PageElement | WebElement) -> WebElement:
        element = self.wait_until_present(target) if isinstance(target, PageElement) else target
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element

    def safe_click(self, element: PageElement) -> None:
        web_element = self.wait_until_clickable(element)
        self.scroll_to(web_element)
        try:
            web_element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", web_element)

    def clear_and_type(self, element: PageElement, value: str) -> None:
        web_element = self.wait_until_visible(element)
        self.scroll_to(web_element)
        web_element.clear()
        web_element.send_keys(value)

    def current_url(self) -> str:
        return self.driver.current_url

    def wait_for_absence_or_ignore(self, element: PageElement) -> None:
        try:
            self.wait_until_invisible(element)
        except TimeoutException:
            return

    def _build_url(self, path: str, params: dict[str, str] | None = None) -> str:
        url = urljoin(f"{self.base_url}/", path.lstrip("/"))
        if not params:
            return url

        separator = "&" if "?" in url else "?"
        return f"{url}{separator}{urlencode(params)}"
