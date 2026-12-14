"""Checkout customer-information validation and boundary tests."""

import pytest

from pages.checkout_info_page import CheckoutInfoPage
from utilities.workflows import cart_with_items


def open_checkout_form(inventory):
    cart_with_items(inventory, ["Sauce Labs Backpack"]).checkout()
    return CheckoutInfoPage(inventory.driver, inventory.timeout)


def test_TC_CHK_001_valid_customer_information_opens_overview(standard_inventory):
    form = open_checkout_form(standard_inventory)
    form.fill("Mike", "Lindayao", "1000")
    form.submit()

    assert "checkout-step-two.html" in standard_inventory.driver.current_url


@pytest.mark.parametrize(
    "first_name,last_name,postal_code,expected_message",
    [
        pytest.param("", "Lindayao", "1000", "First Name is required", id="TC-CHK-002-empty-first-name"),
        pytest.param("Mike", "", "1000", "Last Name is required", id="TC-CHK-003-empty-last-name"),
        pytest.param("Mike", "Lindayao", "", "Postal Code is required", id="TC-CHK-004-empty-postal-code"),
        pytest.param("", "", "", "First Name is required", id="TC-CHK-005-empty-all-fields"),
    ],
)
def test_checkout_required_fields(
    standard_inventory, first_name, last_name, postal_code, expected_message
):
    form = open_checkout_form(standard_inventory)
    form.fill(first_name, last_name, postal_code)
    form.submit()

    assert expected_message in form.error_message()
    assert "checkout-step-one.html" in standard_inventory.driver.current_url


def test_TC_CHK_006_numeric_postal_code_is_accepted(standard_inventory):
    form = open_checkout_form(standard_inventory)
    form.fill("Mike", "Lindayao", "1000")
    form.submit()

    assert "checkout-step-two.html" in standard_inventory.driver.current_url


def test_TC_CHK_007_alphanumeric_postal_code_is_accepted(standard_inventory):
    form = open_checkout_form(standard_inventory)
    form.fill("Mike", "Lindayao", "A1B 2C3")
    form.submit()

    assert "checkout-step-two.html" in standard_inventory.driver.current_url


@pytest.mark.boundary
def test_TC_CHK_008_long_but_valid_customer_names_are_accepted(standard_inventory):
    form = open_checkout_form(standard_inventory)
    first_name = "M" * 50
    last_name = "L" * 50
    form.fill(first_name, last_name, "1000")
    form.submit()

    assert "checkout-step-two.html" in standard_inventory.driver.current_url


def test_TC_CHK_009_cancel_returns_to_cart(standard_inventory):
    form = open_checkout_form(standard_inventory)
    form.cancel()

    assert "cart.html" in standard_inventory.driver.current_url
