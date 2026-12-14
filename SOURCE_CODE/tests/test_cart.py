"""Shopping cart navigation, data, and removal tests."""

from pages.cart_page import CartPage
from utilities.workflows import cart_with_items


def test_TC_CART_001_open_cart_page(standard_inventory):
    standard_inventory.open_cart()
    cart = CartPage(standard_inventory.driver, standard_inventory.timeout)
    cart.wait_loaded()

    assert cart.wait_visible(cart.TITLE).text == "Your Cart"


def test_TC_CART_002_selected_product_name_is_in_cart(standard_inventory):
    cart = cart_with_items(standard_inventory, ["Sauce Labs Backpack"])

    assert cart.item_names() == ["Sauce Labs Backpack"]


def test_TC_CART_003_selected_product_price_is_in_cart(standard_inventory):
    expected_price = standard_inventory.product_price("Sauce Labs Backpack")
    cart = cart_with_items(standard_inventory, ["Sauce Labs Backpack"])

    assert cart.item_prices() == [expected_price]


def test_TC_CART_004_cart_quantity_is_one_per_product(standard_inventory):
    cart = cart_with_items(standard_inventory, ["Sauce Labs Bike Light"])

    assert cart.item_quantities() == [1]


def test_TC_CART_005_remove_product_from_cart(standard_inventory):
    cart = cart_with_items(standard_inventory, ["Sauce Labs Backpack"])
    cart.remove_product("Sauce Labs Backpack")

    assert cart.item_names() == []


def test_TC_CART_006_remove_all_products_from_cart(standard_inventory):
    names = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    cart = cart_with_items(standard_inventory, names)
    for name in names:
        cart.remove_product(name)

    assert cart.item_names() == []


def test_TC_CART_007_continue_shopping_returns_to_inventory(standard_inventory):
    cart = cart_with_items(standard_inventory, ["Sauce Labs Backpack"])
    cart.continue_shopping()

    assert "inventory.html" in standard_inventory.driver.current_url
    assert len(standard_inventory.product_cards()) == 6


def test_TC_CART_008_checkout_opens_customer_information(standard_inventory):
    cart = cart_with_items(standard_inventory, ["Sauce Labs Backpack"])
    cart.checkout()

    assert "checkout-step-one.html" in standard_inventory.driver.current_url


def test_TC_CART_009_empty_cart_is_displayed_without_line_items(standard_inventory):
    standard_inventory.open_cart()
    cart = CartPage(standard_inventory.driver, standard_inventory.timeout)
    cart.wait_loaded()

    assert cart.item_names() == []
    assert not standard_inventory.driver.find_elements(*standard_inventory.CART_BADGE)


def test_TC_CART_010_multiple_selected_items_are_listed_once_each(standard_inventory):
    names = ["Sauce Labs Bike Light", "Sauce Labs Onesie"]
    cart = cart_with_items(standard_inventory, names)

    assert set(cart.item_names()) == set(names)
    assert len(cart.item_names()) == 2
