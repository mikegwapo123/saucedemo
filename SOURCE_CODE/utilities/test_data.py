"""Test accounts, inventory facts, and checkout data used by the suite."""

from decimal import Decimal

BASE_PASSWORD = "secret_sauce"

ACCOUNTS = {
    "standard_user": "normal account; used for expected shopping flows",
    "locked_out_user": "login is rejected with a locked-out message",
    "problem_user": "official anomaly-characterization account",
    "performance_glitch_user": "may respond more slowly than standard_user",
    "error_user": "official application-error characterization account",
    "visual_user": "official visual-inconsistency characterization account",
}

PRODUCTS = {
    "Sauce Labs Backpack": Decimal("29.99"),
    "Sauce Labs Bike Light": Decimal("9.99"),
    "Sauce Labs Bolt T-Shirt": Decimal("15.99"),
    "Sauce Labs Fleece Jacket": Decimal("49.99"),
    "Sauce Labs Onesie": Decimal("7.99"),
    "Test.allTheThings() T-Shirt (Red)": Decimal("15.99"),
}

CHECKOUT_CUSTOMER = {
    "first_name": "Mike",
    "last_name": "Lindayao",
    "postal_code": "1000",
}
