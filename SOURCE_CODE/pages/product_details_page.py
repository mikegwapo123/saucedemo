"""Product detail page queries."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    NAME = (By.CSS_SELECTOR, ".inventory_details_name")
    PRICE = (By.CSS_SELECTOR, ".inventory_details_price")
    DESCRIPTION = (By.CSS_SELECTOR, ".inventory_details_desc")
    BACK_BUTTON = (By.ID, "back-to-products")

    def wait_loaded(self) -> None:
        self.wait_visible(self.NAME)
        self.wait_visible(self.DESCRIPTION)

    def back_to_products(self) -> None:
        self.click(self.BACK_BUTTON)
        self.wait_url_contains("inventory.html")
