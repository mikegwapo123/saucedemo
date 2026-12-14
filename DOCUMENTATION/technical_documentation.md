# Technical Documentation

## Architecture

```text
Pytest test module
       |
       +-- fixtures in SOURCE_CODE/conftest.py
       |       +-- Settings
       |       +-- Chrome/Firefox WebDriver
       |       +-- automatic failure screenshot hook
       |
       +-- Page Objects in SOURCE_CODE/pages/
       |       +-- BasePage: explicit waits and interactions
       |       +-- Login, Inventory, Product Details, Cart
       |       +-- Checkout Information, Overview, Completion
       |
       +-- Utilities: test data, workflows, Decimal parsing,
           evidence screenshots, JUnit-to-documentation generator
```

## Configuration

`config/settings.py` reads `SAUCEDEMO_BASE_URL`, `BROWSER`, `HEADLESS`, `WAIT_TIMEOUT`, and `PAGE_LOAD_TIMEOUT`. Chrome is the default. Browser construction uses Selenium Manager, so the project does not pin a machine-specific driver executable.

## Page Object Model

Each page object defines stable locators and operations for one page. Tests assert visible outcomes and do not duplicate locator strategy. `BasePage` centralizes clickability, visibility, URL waits, and timeout context.

Locators demonstrate IDs, the `name` attribute, CSS selectors, and relative XPath; no coordinate clicks are used. Dynamic page readiness is synchronized with Selenium expected conditions and `WebDriverWait`.

## Fixtures and isolation

The `driver` fixture creates one browser per test and quits it after the test. `standard_inventory` establishes the common authenticated state for shopping modules. Fresh sessions avoid cross-test cart and authentication state leakage. `pytest-xdist` is installed as an optional capability, but parallel runs are not enabled by default because the public demo is shared.

## Failure evidence and error classification

The `pytest_runtest_makereport` hook captures a timestamp-unique screenshot for a failed setup or test call while the driver is available. The file is linked in the HTML report. `WebDriverException` and file-system errors during capture are appended to report sections instead of silently being ignored. If no driver was created, the setup/automation error remains in Pytest output and no false screenshot is claimed.

## Test data and arithmetic

Public training credentials and standard catalog values are centralized in `utilities/test_data.py`. Prices are parsed into `Decimal`; tax is compared as 8% of the displayed subtotal rounded to two decimal places, avoiding binary floating-point drift.

## Reports and test case traceability

`pytest.ini` enables `pytest-html` and JUnit XML. Each test name or parametrized ID includes a documented case ID. `utilities/generate_results.py` validates that all case IDs have exactly one JUnit result, then writes the CSV/Markdown case records and summary JSON/Markdown from the actual execution. It rejects missing, duplicate, or undocumented results.

## Special accounts

The public accounts are not interchangeable. The locked account must be rejected; the other special accounts are characterized for login and inventory availability only in this suite. Their designed anomalies and performance differences are not reported as general application defects.

## Extending the suite

1. Add or update a Page Object locator/action.
2. Add a test with an ID matching `TC-MODULE-NNN`.
3. Add the same ID and scenario metadata to `utilities/test_case_catalog.py`.
4. Run `python -m pytest`.
5. Run `python -m utilities.generate_results`.
6. Review any failure and screenshot before modifying the verified-defect log.
