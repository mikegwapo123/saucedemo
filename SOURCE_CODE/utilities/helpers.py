"""Small helpers shared by tests and page objects."""

import re
from decimal import Decimal

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait


def money_value(label: str) -> Decimal:
    """Convert a UI currency label such as '$29.99' to Decimal."""
    match = re.search(r"-?\$?([0-9]+(?:\.[0-9]{2})?)", label.replace(",", ""))
    if not match:
        raise ValueError(f"Could not parse a currency amount from {label!r}.")
    return Decimal(match.group(1))


def wait_for_inventory(driver: WebDriver, timeout: int = 20) -> bool:
    """Wait until the inventory route and its product list are both ready."""
    return WebDriverWait(driver, timeout).until(
        lambda current: "inventory.html" in current.current_url
        and bool(current.find_elements("css selector", ".inventory_item"))
    )
