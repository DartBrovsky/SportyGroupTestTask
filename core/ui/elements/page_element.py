from dataclasses import dataclass

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

SearchContext = WebDriver | WebElement


@dataclass(frozen=True)
class PageElement:
    """Small wrapper around Selenium locators with readable element actions."""

    by: str
    value: str
    name: str

    @classmethod
    def id(cls, value: str, name: str) -> "PageElement":
        return cls(By.ID, value, name)

    @classmethod
    def css(cls, value: str, name: str) -> "PageElement":
        return cls(By.CSS_SELECTOR, value, name)

    @classmethod
    def xpath(cls, value: str, name: str) -> "PageElement":
        return cls(By.XPATH, value, name)

    @property
    def locator(self) -> tuple[str, str]:
        return self.by, self.value

    def find(self, context: SearchContext) -> WebElement:
        return context.find_element(*self.locator)

    def find_all(self, context: SearchContext) -> list[WebElement]:
        return context.find_elements(*self.locator)

    def click(self, context: SearchContext) -> None:
        self.find(context).click()

    def type(self, context: SearchContext, value: str, *, clear: bool = True) -> None:
        element = self.find(context)
        if clear:
            element.clear()
        element.send_keys(value)

    def text(self, context: SearchContext) -> str:
        return self.find(context).text

    def is_visible(self, context: SearchContext) -> bool:
        try:
            return self.find(context).is_displayed()
        except NoSuchElementException:
            return False

    def is_enabled(self, context: SearchContext) -> bool:
        try:
            element = self.find(context)
            return element.is_displayed() and element.is_enabled()
        except NoSuchElementException:
            return False
