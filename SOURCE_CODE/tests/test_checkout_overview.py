"""Checkout overview calculations and actions."""

from decimal import Decimal, ROUND_HALF_UP

import pytest

from pages.complete_page import CompletePage
from pages.inventory_page import InventoryPage
from utilities.helpers import money_value
from utilities.test_data import PRODUCTS
from utilities.workflows import checkout_overview


def test_TC_OVR_001_selected_items_are_displayed(standard_inventory):
    names = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    overview = checkout_overview(standard_inventory, names)

    assert set(overview.item_names()) == set(names)


def test_TC_OVR_002_subtotal_matches_single_item_price(standard_inventory, settings):
    names = ["Sauce Labs Backpack"]
    overview = checkout_overview(standard_inventory, names)

    assert money_value(overview.summary_value(overview.SUBTOTAL)) == PRODUCTS[names[0]]


def test_TC_OVR_003_tax_is_eight_percent_of_subtotal(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Backpack"])
    subtotal = money_value(overview.summary_value(overview.SUBTOTAL))
    expected_tax = (subtotal * Decimal("0.08")).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )

    assert money_value(overview.summary_value(overview.TAX)) == expected_tax


def test_TC_OVR_004_total_equals_subtotal_plus_tax(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Backpack"])
    subtotal = money_value(overview.summary_value(overview.SUBTOTAL))
    tax = money_value(overview.summary_value(overview.TAX))

    assert money_value(overview.summary_value(overview.TOTAL)) == subtotal + tax


def test_TC_OVR_005_cancel_returns_to_inventory(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Backpack"])
    overview.cancel()

    assert "inventory.html" in standard_inventory.driver.current_url


def test_TC_OVR_006_finish_completes_order(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Backpack"])
    overview.finish()
    complete = CompletePage(standard_inventory.driver, standard_inventory.timeout)
    complete.wait_loaded()

    assert "checkout-complete.html" in standard_inventory.driver.current_url


def test_TC_OVR_007_multiple_item_subtotal_is_correct(standard_inventory, settings):
    names = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
    overview = checkout_overview(standard_inventory, names)
    expected = sum((PRODUCTS[name] for name in names), Decimal("0.00"))

    assert money_value(overview.summary_value(overview.SUBTOTAL)) == expected


@pytest.mark.regression
def test_TC_OVR_008_summary_items_match_cart_selection(standard_inventory, settings):
    names = ["Sauce Labs Onesie", "Sauce Labs Fleece Jacket"]
    overview = checkout_overview(standard_inventory, names)

    assert overview.item_names() == names
