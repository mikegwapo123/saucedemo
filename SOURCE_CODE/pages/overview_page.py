"""Checkout overview calculations and final-order actions."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class OverviewPage(BasePage):
    ITEMS = (By.CSS_SELECTOR, ".cart_item")
    NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    SUBTOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    CANCEL = (By.ID, "cancel")
    FINISH = (By.ID, "finish")

    def item_names(self) -> list[str]:
        return [
            item.find_element(*self.NAME).text.strip()
            for item in self.driver.find_elements(*self.ITEMS)
        ]

    def summary_value(self, locator: tuple[str, str]) -> str:
        return self.wait_visible(locator).text.strip()

    def cancel(self) -> None:
        self.click(self.CANCEL)
        self.wait_url_contains("inventory.html")

    def finish(self) -> None:
        self.click(self.FINISH)
        self.wait_url_contains("checkout-complete.html")
