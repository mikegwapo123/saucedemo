"""Reusable high-level user journeys for checkout tests."""

from pages.cart_page import CartPage
from pages.checkout_info_page import CheckoutInfoPage
from pages.inventory_page import InventoryPage
from pages.overview_page import OverviewPage
from utilities.test_data import CHECKOUT_CUSTOMER


def cart_with_items(inventory: InventoryPage, product_names: list[str]) -> CartPage:
    for product_name in product_names:
        inventory.add_product(product_name)
    inventory.open_cart()
    cart = CartPage(inventory.driver, inventory.timeout)
    cart.wait_loaded()
    return cart


def checkout_overview(
    inventory: InventoryPage,
    product_names: list[str],
    customer: dict[str, str] | None = None,
) -> OverviewPage:
    cart = cart_with_items(inventory, product_names)
    cart.checkout()
    checkout = CheckoutInfoPage(inventory.driver, inventory.timeout)
    data = customer or CHECKOUT_CUSTOMER
    checkout.fill(
        data["first_name"],
        data["last_name"],
        data["postal_code"],
    )
    checkout.submit_for_overview()
    overview = OverviewPage(inventory.driver, inventory.timeout)
    overview.wait_visible(overview.FINISH)
    return overview
