"""Customer information form for checkout."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    CANCEL = (By.ID, "cancel")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def fill(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)

    def submit(self) -> None:
        self.click(self.CONTINUE)

    def submit_for_overview(self) -> None:
        self.click_and_wait_for_url(self.CONTINUE, "checkout-step-two.html")

    def error_message(self) -> str:
        return self.wait_visible(self.ERROR).text.strip()

    def cancel(self) -> None:
        self.click_and_wait_for_url(self.CANCEL, "cart.html")
