"""Order completion page."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CompletePage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    HEADER = (By.CSS_SELECTOR, ".complete-header")
    MESSAGE = (By.CSS_SELECTOR, ".complete-text")
    BACK_HOME = (By.ID, "back-to-products")

    def wait_loaded(self) -> None:
        self.wait_visible(self.HEADER)
        self.wait_url_contains("checkout-complete.html")

    def back_to_products(self) -> None:
        self.click(self.BACK_HOME)
        self.wait_url_contains("inventory.html")
