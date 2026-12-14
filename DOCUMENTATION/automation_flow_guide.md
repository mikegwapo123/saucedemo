# SauceDemo Automation Flow and Code Guide

## What this project does

This project is a Python, Pytest, and Selenium test suite for the public SauceDemo training website. The website is the system under test; the local Python code opens it in Chrome and performs browser actions, then checks the results. It does not add code to SauceDemo itself.

The code uses the Page Object Model (POM): page classes contain locators and actions, while test modules describe scenarios and assertions.

## Main browser flow

```text
Login
  -> Inventory
       -> Product Details -> Inventory
       -> Cart
            -> Continue Shopping -> Inventory
            -> Checkout Information
                 -> validation error -> remain on Checkout Information
                 -> valid data -> Checkout Overview
                      -> Cancel -> Inventory
                      -> Finish -> Order Complete
                                     -> Back Home -> Inventory
       -> Navigation menu -> Logout -> Login
```

Each test receives a fresh browser session. Tests that need an authenticated inventory page use the `standard_inventory` fixture, which logs in as `standard_user` before the test begins.

## Page-by-page flow and implementation

### 1. Login

**Page object:** [`login_page.py`](../SOURCE_CODE/pages/login_page.py)  
**Tests:** [`test_login.py`](../SOURCE_CODE/tests/test_login.py)

`LoginPage.open()` opens the configured base URL and waits for the username field. `login(username, password)` enters credentials and selects the login button.

The tests cover valid login, invalid or empty credentials, the locked-out account, special demo accounts, password masking, and dismissing a validation message. A successful standard login should reach `inventory.html`.

### 2. Inventory

**Page object:** [`inventory_page.py`](../SOURCE_CODE/pages/inventory_page.py)  
**Tests:** [`test_inventory.py`](../SOURCE_CODE/tests/test_inventory.py)

`InventoryPage.wait_loaded()` waits for the Products heading and product cards. The page object reads product names and prices, opens product details or the cart, adds and removes products, sorts the list, reads the cart badge, and logs out.

The tests check the six products and their prices, sorting, product images, product actions, cart counts, and navigation to product details. Adding a product changes its action to Remove and updates the cart badge.

### 3. Product Details

**Page object:** [`product_details_page.py`](../SOURCE_CODE/pages/product_details_page.py)  
**Tests:** [`test_inventory.py`](../SOURCE_CODE/tests/test_inventory.py)

Selecting a product name on the inventory opens its detail page. The detail page exposes the name, price, and description. `back_to_products()` returns to the inventory. The inventory tests also check that the browser Back button returns to the product list.

### 4. Cart

**Page object:** [`cart_page.py`](../SOURCE_CODE/pages/cart_page.py)  
**Tests:** [`test_cart.py`](../SOURCE_CODE/tests/test_cart.py)

The cart page reads item names, prices, and quantities. It can remove items, return to inventory with Continue Shopping, or proceed to Checkout Information.

Tests cover an empty cart, selected items, quantities, prices, removal, and both navigation actions.

### 5. Checkout Information

**Page object:** [`checkout_info_page.py`](../SOURCE_CODE/pages/checkout_info_page.py)  
**Tests:** [`test_checkout_info.py`](../SOURCE_CODE/tests/test_checkout_info.py)

The form accepts first name, last name, and postal code. `submit()` is used by tests that verify both valid submissions and required-field errors. `submit_for_overview()` is used by the shared successful-checkout workflow and waits for the overview route. `cancel()` returns to the cart.

Tests cover valid data, each missing required field, all fields empty, numeric and alphanumeric postal codes, long names, and cancellation.

### 6. Checkout Overview

**Page object:** [`overview_page.py`](../SOURCE_CODE/pages/overview_page.py)  
**Tests:** [`test_checkout_overview.py`](../SOURCE_CODE/tests/test_checkout_overview.py)

The overview lists the selected products and displays subtotal, tax, and total. Tests compare these values with the product catalog, including the 8% tax calculation and multi-item subtotal. The page can cancel the checkout or finish the order.

### 7. Order Complete

**Page object:** [`complete_page.py`](../SOURCE_CODE/pages/complete_page.py)  
**Tests:** [`test_order_logout.py`](../SOURCE_CODE/tests/test_order_logout.py)

After Finish, the completion page displays an order confirmation and dispatch message. `back_to_products()` returns to inventory. Tests verify the confirmation, return navigation, and logout after an order.

### 8. Logout and access control

**Page object:** [`inventory_page.py`](../SOURCE_CODE/pages/inventory_page.py) and [`login_page.py`](../SOURCE_CODE/pages/login_page.py)  
**Tests:** [`test_order_logout.py`](../SOURCE_CODE/tests/test_order_logout.py)

Logout is selected from the inventory navigation menu. Tests verify that logout returns to Login and that directly requesting the inventory after logout does not restore an authenticated session.

## How a test is executed

1. Pytest reads the project-root [`pytest.ini`](../pytest.ini). It limits collection to `SOURCE_CODE/tests`, adds `SOURCE_CODE` to the import path, registers the test markers, and configures HTML and JUnit reports.
2. Pytest loads fixtures and hooks from [`conftest.py`](../SOURCE_CODE/conftest.py).
3. The session-scoped `settings` fixture reads values from [`settings.py`](../SOURCE_CODE/config/settings.py).
4. The per-test `driver` fixture starts Chrome or Firefox, configures timeouts, yields the browser to the test, and closes it after the test.
5. Tests use page objects and shared workflows rather than repeating selectors and browser setup.
6. Assertions compare the observed page state with expected results.
7. If setup or a test fails while the browser is available, the Pytest hook saves a screenshot to `SCREENSHOTS/` and attaches it to the HTML report.

Chrome's password-manager prompts are disabled only in the Selenium-created test profile. The user's normal Chrome settings are not changed. Visible runs pause briefly after browser actions; headless runs do not add this display delay.

## Test modules

| Test module | Coverage | Number of cases |
|---|---|---:|
| [`test_login.py`](../SOURCE_CODE/tests/test_login.py) | Login, validation, account behavior | 13 |
| [`test_inventory.py`](../SOURCE_CODE/tests/test_inventory.py) | Inventory, details, sorting, product actions | 16 |
| [`test_cart.py`](../SOURCE_CODE/tests/test_cart.py) | Cart contents, removal, navigation | 10 |
| [`test_checkout_info.py`](../SOURCE_CODE/tests/test_checkout_info.py) | Checkout form validation and boundaries | 9 |
| [`test_checkout_overview.py`](../SOURCE_CODE/tests/test_checkout_overview.py) | Order summary and calculations | 8 |
| [`test_order_logout.py`](../SOURCE_CODE/tests/test_order_logout.py) | Order confirmation, logout, access control | 8 |
| **Total** |  | **64** |

Parametrized tests run once for each data row; each execution has its own test ID.

## Code and support-file map

| File or folder | Responsibility |
|---|---|
| [`conftest.py`](../SOURCE_CODE/conftest.py) | Browser and login fixtures; failure screenshot capture |
| [`config/settings.py`](../SOURCE_CODE/config/settings.py) | Website URL, browser, headless mode, and timeouts |
| [`pages/base_page.py`](../SOURCE_CODE/pages/base_page.py) | Explicit waits, common clicks, URL waits, visible-run delay |
| [`pages/`](../SOURCE_CODE/pages) | Locators and actions for each SauceDemo page |
| [`utilities/workflows.py`](../SOURCE_CODE/utilities/workflows.py) | Reusable cart and successful-checkout journeys |
| [`utilities/test_data.py`](../SOURCE_CODE/utilities/test_data.py) | Demo accounts, product prices, and customer data |
| [`utilities/helpers.py`](../SOURCE_CODE/utilities/helpers.py) | Currency parsing with `Decimal` and inventory wait helper |
| [`utilities/evidence.py`](../SOURCE_CODE/utilities/evidence.py) | Named screenshots for successful scenarios |
| [`utilities/test_case_catalog.py`](../SOURCE_CODE/utilities/test_case_catalog.py) | Documented test-case IDs and expected results |
| [`utilities/generate_results.py`](../SOURCE_CODE/utilities/generate_results.py) | Converts JUnit results into CSV, Markdown, and summary reports |
| [`utilities/build_presentation.py`](../SOURCE_CODE/utilities/build_presentation.py) | Builds the PowerPoint from test-case and result data |
| [`requirements.txt`](../SOURCE_CODE/requirements.txt) | Python packages required by the test project |
| [`run_tests.bat`](../run_tests.bat) | Starts the full suite in visible Chrome from Windows |

The reusable checkout path is implemented in [`workflows.py`](../SOURCE_CODE/utilities/workflows.py): add the requested products, open the cart, proceed to checkout, enter valid customer details, and return the overview page to the test.

## Running and reviewing the automation

From the project root, run the suite in headless mode:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

To see Chrome perform the actions, double-click [`run_tests.bat`](../run_tests.bat). It runs the suite in visible mode and pauses briefly after browser actions. Keep its command window and Chrome open until the run completes.

The configured reports are written to `TEST_REPORTS/test_report.html` and `TEST_REPORTS/junit.xml`. Named successful screenshots and failure screenshots are written to `SCREENSHOTS/`.
