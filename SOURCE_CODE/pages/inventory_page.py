"""Inventory page actions and product-level queries."""

from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    MENU_CLOSE = (By.ID, "react-burger-cross-btn")

    def wait_loaded(self) -> None:
        self.wait_visible(self.TITLE)
        self.wait_visible(self.ITEMS)

    def product_cards(self):
        self.wait_visible(self.ITEMS)
        return self.driver.find_elements(*self.ITEMS)

    def product_names(self) -> list[str]:
        return [
            card.find_element(*self.PRODUCT_NAME).text.strip()
            for card in self.product_cards()
        ]

    def product_prices(self) -> list[str]:
        return [
            card.find_element(*self.PRODUCT_PRICE).text.strip()
            for card in self.product_cards()
        ]

    def product_card(self, name: str):
        for card in self.product_cards():
            if card.find_element(*self.PRODUCT_NAME).text.strip() == name:
                return card
        raise NoSuchElementException(f"Product {name!r} is not in the inventory.")

    def product_price(self, name: str) -> str:
        return self.product_card(name).find_element(*self.PRODUCT_PRICE).text.strip()

    def add_product(self, name: str) -> None:
        self.click_element(
            self.product_card(name).find_element(By.XPATH, ".//button")
        )

    def remove_product(self, name: str) -> None:
        self.click_element(
            self.product_card(name).find_element(By.XPATH, ".//button")
        )

    def product_action_label(self, name: str) -> str:
        return self.product_card(name).find_element(
            By.XPATH, ".//button"
        ).text.strip()

    def open_product(self, name: str) -> None:
        self.click_element(
            self.product_card(name).find_element(*self.PRODUCT_NAME)
        )

    def sort_by(self, value: str) -> None:
        Select(self.wait_visible(self.SORT)).select_by_value(value)

    def cart_count(self) -> int:
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self) -> None:
        self.click_and_wait_for_url(self.CART_LINK, "cart.html")

    def logout(self) -> None:
        self.click(self.MENU_BUTTON)
        self.wait_visible(self.LOGOUT_LINK)
        self.click(self.LOGOUT_LINK)
        self.wait_visible((By.ID, "login-button"))

    def menu_is_open(self) -> bool:
        return bool(self.driver.find_elements(*self.MENU_CLOSE))
