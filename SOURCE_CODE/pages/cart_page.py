"""Shopping cart page interactions."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".cart_item")
    NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    QUANTITY = (By.CSS_SELECTOR, ".cart_quantity")
    CONTINUE = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def wait_loaded(self) -> None:
        self.wait_visible(self.TITLE)
        self.wait_url_contains("cart.html")

    def item_cards(self):
        return self.driver.find_elements(*self.ITEMS)

    def item_names(self) -> list[str]:
        return [
            card.find_element(*self.NAME).text.strip()
            for card in self.item_cards()
        ]

    def item_prices(self) -> list[str]:
        return [
            card.find_element(*self.PRICE).text.strip()
            for card in self.item_cards()
        ]

    def item_quantities(self) -> list[int]:
        return [
            int(card.find_element(*self.QUANTITY).text.strip())
            for card in self.item_cards()
        ]

    def remove_product(self, name: str) -> None:
        for card in self.item_cards():
            if card.find_element(*self.NAME).text.strip() == name:
                self.click_element(card.find_element(By.CSS_SELECTOR, "button"))
                return
        raise AssertionError(f"Product {name!r} is not in the cart.")

    def continue_shopping(self) -> None:
        self.click_and_wait_for_url(self.CONTINUE, "inventory.html")

    def checkout(self) -> None:
        self.click_and_wait_for_url(self.CHECKOUT, "checkout-step-one.html")
