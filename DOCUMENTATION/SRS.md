# Software Requirements Specification (SRS)

**System:** SauceDemo Automated Test Framework  
**Version:** 1.0  
**Prepared by:** Mike A. Lindayao  
**Date:** 2026-12-11

## 1. Purpose

This SRS defines the requirements for an automated test framework that evaluates the public SauceDemo web application through Chrome or, when available, Firefox. The framework is a QA tool and does not change the target application.

## 2. Scope

In scope are six functional modules: authentication, product inventory, shopping cart, checkout information, checkout overview, and order completion/logout. Test evidence includes Pytest output, a self-contained HTML report, JUnit XML, CSV/Markdown case records, and screenshots.

Out of scope are payment processing, real customer data, backend/API testing, penetration testing, performance/load testing, and tests that alter or administer the public target outside its normal UI.

## 3. Users and operating environment

- **Tester:** runs and reviews the automated suite.
- **Target user:** SauceDemo's simulated shopper.
- **Environment:** Windows, Python 3.10+, Google Chrome, Selenium WebDriver, Pytest, and an internet connection.
- **Target URL:** `https://www.saucedemo.com/`

## 4. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The framework shall open SauceDemo and authenticate using supplied test-account data. |
| FR-02 | The suite shall validate successful login, invalid credentials, required-field errors, and locked-out-account behavior. |
| FR-03 | The suite shall verify inventory visibility, names, prices, details, sorting, and add/remove actions. |
| FR-04 | The suite shall verify cart contents, quantities, removals, and checkout navigation. |
| FR-05 | The suite shall validate checkout required fields, valid values, boundary-sized names, and cancellation. |
| FR-06 | The suite shall verify overview line items, subtotal, tax, total, cancellation, and order completion. |
| FR-07 | The suite shall validate confirmation, return-to-products navigation, logout, and unauthenticated access control. |
| FR-08 | Every automated test shall have a documented ID, expected result, and actual execution status. |
| FR-09 | Pytest shall produce HTML and JUnit reports from real execution data. |
| FR-10 | The framework shall save a uniquely named screenshot when a test fails and WebDriver remains available. |
| FR-11 | Special accounts shall be treated as characterization accounts; their expected behavior shall not be conflated with standard-user requirements. |

## 5. Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | Browser synchronization shall use explicit waits; fixed `time.sleep()` delays shall not be used. |
| NFR-02 | Page objects shall isolate Selenium locators and actions from test assertions. |
| NFR-03 | Tests shall be independently repeatable using a fresh browser session per test. |
| NFR-04 | Reports and screenshots shall use relative, portable project paths. |
| NFR-05 | Errors shall retain actionable exception context; failures shall not silently default to success. |
| NFR-06 | The setup and test commands shall be documented for Windows PowerShell and VS Code. |
| NFR-07 | Public demo credentials may be used only for the target demo; personal credentials shall not be stored. |

## 6. Interfaces and data

The framework interacts with the application through Selenium WebDriver using element IDs, CSS selectors, and XPath where appropriate. Test inputs use the published SauceDemo accounts and fictional checkout data. Product names and prices are treated as test data and are checked against the public standard catalog.

## 7. Assumptions and constraints

- SauceDemo and the internet connection are available during execution.
- Chrome is installed; Selenium Manager can obtain a matching driver.
- The demo site is shared and may change independently of this project.
- Special accounts deliberately demonstrate unusual behavior. Such behavior is recorded as account characterization, not automatically filed as a defect.
- The suite must not claim a product defect solely because a Selenium test or browser setup failed.

## 8. Acceptance criteria

The project is acceptable when the framework collects at least 50 automated test cases across all six modules, uses POM/fixtures/parametrization/explicit waits, captures failure screenshots when possible, produces an HTML report, and documents actual run results and any verified defects.
