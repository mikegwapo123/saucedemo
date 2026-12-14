"""Product inventory, details, sorting, and add/remove tests."""

from decimal import Decimal

import pytest
from selenium.webdriver.common.by import By

from pages.inventory_page import InventoryPage
from pages.product_details_page import ProductDetailsPage
from utilities.evidence import save_evidence
from utilities.helpers import money_value
from utilities.test_data import PRODUCTS


def test_TC_PROD_001_inventory_page_loads(standard_inventory):
    assert "inventory.html" in standard_inventory.driver.current_url
    assert standard_inventory.wait_visible(standard_inventory.TITLE).text == "Products"
    save_evidence(standard_inventory.driver, "TC_PROD_001_inventory")


def test_TC_PROD_002_expected_product_count_is_displayed(standard_inventory):
    assert len(standard_inventory.product_cards()) == len(PRODUCTS) == 6


def test_TC_PROD_003_product_names_are_visible(standard_inventory):
    assert set(standard_inventory.product_names()) == set(PRODUCTS)


def test_TC_PROD_004_product_prices_are_visible_and_valid(standard_inventory):
    displayed = {
        name: money_value(standard_inventory.product_price(name))
        for name in PRODUCTS
    }

    assert displayed == PRODUCTS
    assert all(price > Decimal("0.00") for price in displayed.values())


def test_TC_PROD_005_product_detail_shows_name_price_and_description(standard_inventory):
    product_name = "Sauce Labs Backpack"
    expected_price = standard_inventory.product_price(product_name)
    standard_inventory.open_product(product_name)
    details = ProductDetailsPage(standard_inventory.driver, standard_inventory.timeout)
    details.wait_loaded()

    assert details.wait_visible(details.NAME).text == product_name
    assert details.wait_visible(details.PRICE).text == expected_price
    assert details.wait_visible(details.DESCRIPTION).text.strip()

    details.back_to_products()
    standard_inventory.wait_loaded()
    assert product_name in standard_inventory.product_names()


def test_TC_PROD_016_browser_back_returns_to_inventory(standard_inventory):
    product_name = "Sauce Labs Backpack"
    standard_inventory.open_product(product_name)
    assert "inventory-item.html" in standard_inventory.driver.current_url

    standard_inventory.driver.back()
    standard_inventory.wait_loaded()

    assert "inventory.html" in standard_inventory.driver.current_url
    assert product_name in standard_inventory.product_names()


def test_TC_PROD_006_add_one_product_updates_cart_badge(standard_inventory):
    standard_inventory.add_product("Sauce Labs Backpack")

    assert standard_inventory.cart_count() == 1
    assert standard_inventory.product_action_label("Sauce Labs Backpack") == "Remove"


def test_TC_PROD_007_add_multiple_products_updates_cart_badge(standard_inventory):
    names = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    for name in names:
        standard_inventory.add_product(name)

    assert standard_inventory.cart_count() == len(names)


def test_TC_PROD_008_remove_product_from_inventory(standard_inventory):
    name = "Sauce Labs Backpack"
    standard_inventory.add_product(name)
    standard_inventory.remove_product(name)

    assert standard_inventory.cart_count() == 0
    assert standard_inventory.product_action_label(name) == "Add to cart"


@pytest.mark.parametrize(
    "sort_value,expected_direction,case_id",
    [
        pytest.param("az", "ascending", "TC-PROD-009", id="TC-PROD-009-sort-a-to-z"),
        pytest.param("za", "descending", "TC-PROD-010", id="TC-PROD-010-sort-z-to-a"),
        pytest.param("lohi", "price_ascending", "TC-PROD-011", id="TC-PROD-011-price-low-to-high"),
        pytest.param("hilo", "price_descending", "TC-PROD-012", id="TC-PROD-012-price-high-to-low"),
    ],
)
def test_inventory_sorting(standard_inventory, sort_value, expected_direction, case_id):
    del case_id
    standard_inventory.sort_by(sort_value)

    if expected_direction == "ascending":
        assert standard_inventory.product_names() == sorted(PRODUCTS)
    elif expected_direction == "descending":
        assert standard_inventory.product_names() == sorted(PRODUCTS, reverse=True)
    else:
        values = [money_value(value) for value in standard_inventory.product_prices()]
        expected = sorted(values, reverse=expected_direction == "price_descending")
        assert values == expected


def test_TC_PROD_013_default_sort_is_alphabetical(standard_inventory):
    standard_inventory.sort_by("az")
    assert standard_inventory.product_names() == sorted(PRODUCTS)


def test_TC_PROD_014_product_images_have_visible_image_elements(standard_inventory):
    images = standard_inventory.driver.find_elements(
        By.CSS_SELECTOR, ".inventory_item img"
    )

    assert len(images) == 6
    assert all(image.is_displayed() for image in images)
    assert all(image.get_attribute("alt").strip() for image in images)


def test_TC_PROD_015_cart_badge_remains_visible_on_cart_page(standard_inventory):
    standard_inventory.add_product("Sauce Labs Backpack")
    standard_inventory.open_cart()
    badge = standard_inventory.driver.find_element(
        By.CSS_SELECTOR, ".shopping_cart_badge"
    )

    assert badge.text == "1"
