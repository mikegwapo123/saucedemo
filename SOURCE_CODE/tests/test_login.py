"""Login and authentication coverage."""

import pytest
from selenium.webdriver.common.by import By

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utilities.test_data import ACCOUNTS, BASE_PASSWORD
from utilities.evidence import save_evidence


def test_TC_LOGIN_001_standard_user_login(driver, settings):
    login = LoginPage(driver, settings.base_url, settings.wait_timeout)
    login.open()
    login.login("standard_user", BASE_PASSWORD)

    inventory = InventoryPage(driver, settings.wait_timeout)
    inventory.wait_loaded()
    assert "inventory.html" in driver.current_url
    assert len(inventory.product_cards()) == 6
    save_evidence(driver, "TC_LOGIN_001_inventory")


@pytest.mark.parametrize(
    "username,password,expected_message",
    [
        pytest.param(
            "unknown_user",
            BASE_PASSWORD,
            "Username and password do not match any user",
            id="TC-LOGIN-002-invalid-username",
        ),
        pytest.param(
            "standard_user",
            "incorrect_password",
            "Username and password do not match any user",
            id="TC-LOGIN-003-invalid-password",
        ),
        pytest.param("", BASE_PASSWORD, "Username is required", id="TC-LOGIN-004-empty-username"),
        pytest.param("standard_user", "", "Password is required", id="TC-LOGIN-005-empty-password"),
        pytest.param("", "", "Username is required", id="TC-LOGIN-006-empty-form"),
    ],
)
def test_login_validation_messages(driver, settings, username, password, expected_message):
    login = LoginPage(driver, settings.base_url, settings.wait_timeout)
    login.open()
    login.login(username, password)

    assert expected_message in login.error_message()
    assert "inventory.html" not in driver.current_url


def test_TC_LOGIN_007_locked_out_account_is_rejected(driver, settings):
    login = LoginPage(driver, settings.base_url, settings.wait_timeout)
    login.open()
    login.login("locked_out_user", BASE_PASSWORD)

    assert "locked out" in login.error_message().lower()
    assert "inventory.html" not in driver.current_url


@pytest.mark.account
@pytest.mark.parametrize(
    "username,case_id",
    [
        pytest.param("problem_user", "TC-LOGIN-008", id="TC-LOGIN-008-problem-user"),
        pytest.param(
            "performance_glitch_user",
            "TC-LOGIN-009",
            id="TC-LOGIN-009-performance-glitch-user",
        ),
        pytest.param("error_user", "TC-LOGIN-010", id="TC-LOGIN-010-error-user"),
        pytest.param("visual_user", "TC-LOGIN-011", id="TC-LOGIN-011-visual-user"),
    ],
)
def test_special_accounts_can_reach_inventory(driver, settings, username, case_id):
    del case_id
    timeout = max(settings.wait_timeout, 45)
    login = LoginPage(driver, settings.base_url, timeout)
    login.open()
    login.login(username, BASE_PASSWORD)
    inventory = InventoryPage(driver, timeout)
    inventory.wait_loaded()

    assert "inventory.html" in driver.current_url
    assert len(inventory.product_cards()) == 6
    assert username in ACCOUNTS


def test_TC_LOGIN_012_password_field_masks_input(driver, settings):
    login = LoginPage(driver, settings.base_url, settings.wait_timeout)
    login.open()

    assert driver.find_element(*login.PASSWORD).get_attribute("type") == "password"
    assert driver.find_element(By.ID, "login-button").is_displayed()


def test_TC_LOGIN_013_error_message_can_be_dismissed(driver, settings):
    login = LoginPage(driver, settings.base_url, settings.wait_timeout)
    login.open()
    login.login("", "")
    assert login.error_message()

    login.dismiss_error()

    assert not driver.find_elements(*login.ERROR_MESSAGE)
