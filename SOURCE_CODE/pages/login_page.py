"""Login page interactions and validation messages."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.NAME, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE = (By.CSS_SELECTOR, ".error-button")

    def __init__(self, driver, base_url: str, timeout: int = 20) -> None:
        super().__init__(driver, timeout)
        self.base_url = base_url

    def open(self) -> None:
        self.driver.get(self.base_url)
        self.wait_visible(self.USERNAME)

    def login(self, username: str, password: str) -> None:
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def error_message(self) -> str:
        return self.wait_visible(self.ERROR_MESSAGE).text.strip()

    def dismiss_error(self) -> None:
        self.click(self.ERROR_CLOSE)
