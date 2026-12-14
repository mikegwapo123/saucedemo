# Test Plan

## 1. Objective

Assess the functional correctness and user-visible reliability of the SauceDemo training storefront using a repeatable Selenium/Pytest suite. The suite contains 64 documented test cases and maps each executed test to a case ID.

## 2. Scope

### Included

- Login and authentication, including invalid input and locked-out behavior
- Product listing, detail page, prices, sorting, images, and cart actions
- Cart display, quantity, removal, continuation, and checkout transition
- Checkout customer fields, required-field errors, supported postal data, and boundary-length names
- Checkout summary arithmetic, cancellation, and order completion
- Confirmation, logout, and route access after logout
- Characterization login checks for all public special accounts

### Excluded

Real payments, personal data, security penetration tests, load tests, API/backend tests, cross-device layout studies, and assertions that special demo accounts must behave like `standard_user`.

## 3. Test approach

Tests are organized by feature and use Pytest function-scoped browser fixtures. Page Object Model classes own locators and interactions; tests own expectations. Selenium `WebDriverWait` and expected conditions synchronize UI state. Data-driven login and sorting tests use Pytest parametrization. The browser defaults to Chrome, 1920×1080 viewport, and headless mode.

Test types include positive, negative, functional, UI, regression, and boundary tests. Each case has a unique ID and an expected result in `TEST_CASES/test_cases.csv`.

## 4. Test data

- Official shared training accounts and published demo password `secret_sauce`
- Six standard product names and public displayed prices
- Synthetic customer name and postal-code strings; no personal customer information
- Negative login and empty checkout data
- 50-character checkout name values for a boundary-size check

## 5. Environment and tools

| Component | Configuration |
|---|---|
| Operating system | Windows |
| Language | Python 3.10+ |
| Browser | Google Chrome by default; Firefox is optional |
| Automation | Selenium WebDriver 4.x with Selenium Manager |
| Test runner | Pytest 8.x |
| Reports | pytest-html self-contained HTML and JUnit XML |
| IDE/source control | VS Code; Git/GitHub-ready layout |

## 6. Entry criteria

- Target website responds over HTTPS.
- Python and Chrome are installed.
- Dependencies install from `SOURCE_CODE/requirements.txt`.
- Selenium Manager can download/locate a compatible browser driver.

## 7. Exit criteria

- All 64 documented cases are collected and their actual statuses are recorded.
- HTML and JUnit output are produced.
- Every failure is reviewed for application-vs-automation cause.
- Any defect report is supported by standard-account reproduction; special-account anomalies are separately labeled.

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Public demo is unavailable or changes | Record the environment error; rerun when available and do not call it a product defect. |
| Driver/browser version mismatch | Use Selenium Manager and report setup failures distinctly. |
| Timing variation, especially performance_glitch_user | Use explicit waits and a longer wait for characterization login. |
| Shared demo account state | Use an independent browser session per test and avoid parallel execution by default. |
| Special accounts show intentional anomalies | Keep them in account characterization and avoid standard-user assertions on their product behavior. |
| Floating-point price calculations | Parse UI values as `Decimal` and round tax to two decimal places. |

## 9. Execution and reporting

Run `python -m pytest` from `SOURCE_CODE`. The default configuration writes `TEST_REPORTS/test_report.html` and `TEST_REPORTS/junit.xml`. Run `python -m utilities.generate_results` afterward to refresh the actual-results CSV, Markdown, JSON, and summary reports. A test failure is investigated before it is labeled a defect.

## 10. Schedule

| Phase | Activity |
|---|---|
| 1 | Review instructor requirements and define coverage |
| 2 | Build POM framework, fixtures, and tests |
| 3 | Execute against the live public demo and triage |
| 4 | Generate actual result documents and screenshots |
| 5 | Prepare presentation and verify the ZIP package |
