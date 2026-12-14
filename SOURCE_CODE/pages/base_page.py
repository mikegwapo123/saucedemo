"""Common explicit-wait interactions used by page objects."""

import os
import time

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

VISIBLE_ACTION_DELAY_SECONDS = 0.6


class BasePage:
    def __init__(self, driver: WebDriver, timeout: int = 20) -> None:
        self.driver = driver
        self.timeout = timeout

    def wait_visible(self, locator: tuple[str, str]) -> WebElement:
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException as exc:
            raise TimeoutException(
                f"Timed out waiting for visible element {locator!r}."
            ) from exc

    def wait_clickable(self, locator: tuple[str, str]) -> WebElement:
        try:
            return WebDriverWait(self.driver, self.timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException as exc:
            raise TimeoutException(
                f"Timed out waiting for clickable element {locator!r}."
            ) from exc

    def click(self, locator: tuple[str, str]) -> None:
        self.click_element(self.wait_clickable(locator))

    def click_element(self, element: WebElement) -> None:
        element.click()
        self._pause_for_visible_run()

    def click_and_wait_for_url(self, locator: tuple[str, str], text: str) -> str:
        self.click(locator)
        try:
            WebDriverWait(self.driver, min(self.timeout, 3)).until(
                EC.url_contains(text)
            )
        except TimeoutException:
            self.driver.execute_script(
                "arguments[0].click()", self.wait_clickable(locator)
            )
            self._pause_for_visible_run()
        return self.wait_url_contains(text)

    def type_text(self, locator: tuple[str, str], value: str) -> None:
        element = self.wait_visible(locator)
        element.clear()
        if value:
            element.send_keys(value)
        self._pause_for_visible_run()

    def _pause_for_visible_run(self) -> None:
        if os.getenv("HEADLESS", "1").strip().lower() in {"0", "false", "no", "off"}:
            time.sleep(VISIBLE_ACTION_DELAY_SECONDS)

    def wait_url_contains(self, text: str) -> str:
        try:
            WebDriverWait(self.driver, self.timeout).until(
                EC.url_contains(text)
            )
        except TimeoutException as exc:
            raise TimeoutException(
                f"Timed out waiting for URL to contain {text!r}; "
                f"current URL is {self.driver.current_url!r}."
            ) from exc
        return self.driver.current_url
