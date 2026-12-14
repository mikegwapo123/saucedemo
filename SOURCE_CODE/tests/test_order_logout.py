"""Order confirmation, navigation, logout, and access-control tests."""

from selenium.webdriver.common.by import By

from pages.complete_page import CompletePage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utilities.evidence import save_evidence
from utilities.workflows import checkout_overview


def test_TC_ORD_001_complete_successful_transaction(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Backpack"])
    overview.finish()
    complete = CompletePage(standard_inventory.driver, standard_inventory.timeout)
    complete.wait_loaded()

    assert "checkout-complete.html" in standard_inventory.driver.current_url


def test_TC_ORD_002_confirmation_message_is_visible(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Backpack"])
    overview.finish()
    complete = CompletePage(standard_inventory.driver, standard_inventory.timeout)
    complete.wait_loaded()

    assert complete.wait_visible(complete.HEADER).text == "Thank you for your order!"
    assert "dispatched" in complete.wait_visible(complete.MESSAGE).text.lower()
    save_evidence(standard_inventory.driver, "TC_ORD_002_order_confirmation")


def test_TC_ORD_003_back_home_returns_to_products(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Bike Light"])
    overview.finish()
    complete = CompletePage(standard_inventory.driver, standard_inventory.timeout)
    complete.wait_loaded()
    complete.back_to_products()

    assert len(InventoryPage(standard_inventory.driver).product_cards()) == 6


def test_TC_ORD_004_logout_returns_to_login_page(standard_inventory):
    standard_inventory.logout()

    assert standard_inventory.driver.find_element(By.ID, "login-button").is_displayed()
    assert "inventory.html" not in standard_inventory.driver.current_url


def test_TC_ORD_005_inventory_route_is_denied_after_logout(standard_inventory, settings):
    standard_inventory.logout()
    standard_inventory.driver.get(settings.base_url.rstrip("/") + "/inventory.html")
    login = LoginPage(
        standard_inventory.driver, settings.base_url, standard_inventory.timeout
    )

    assert login.wait_visible(login.USERNAME).is_displayed()
    assert "inventory.html" not in standard_inventory.driver.current_url


def test_TC_ORD_006_logout_is_available_from_the_navigation_menu(standard_inventory):
    standard_inventory.click(standard_inventory.MENU_BUTTON)

    assert standard_inventory.menu_is_open()
    assert standard_inventory.wait_visible(standard_inventory.LOGOUT_LINK).is_displayed()


def test_TC_ORD_007_logout_after_completed_order(standard_inventory, settings):
    overview = checkout_overview(standard_inventory, ["Sauce Labs Backpack"])
    overview.finish()
    complete = CompletePage(standard_inventory.driver, standard_inventory.timeout)
    complete.wait_loaded()
    complete.back_to_products()
    standard_inventory.logout()

    assert standard_inventory.driver.find_element(By.ID, "login-button").is_displayed()


def test_TC_ORD_008_login_page_remains_available_after_refresh(driver, settings):
    login = LoginPage(driver, settings.base_url, settings.wait_timeout)
    login.open()
    driver.refresh()

    assert login.wait_visible(login.USERNAME).is_displayed()
    assert login.wait_visible(login.LOGIN_BUTTON).is_displayed()
