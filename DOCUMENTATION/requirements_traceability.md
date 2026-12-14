# Instructor Requirement Traceability

| Guideline requirement | Implementation / evidence |
|---|---|
| Project overview and objectives | `DOCUMENTATION/project_overview.md` |
| SRS with functional and non-functional requirements | `DOCUMENTATION/SRS.md` |
| Test plan, scope, resources, risks, and exit criteria | `DOCUMENTATION/test_plan.md` |
| Scenarios for all six modules | `DOCUMENTATION/test_scenarios.md` |
| At least 50 test cases with expected and actual results | `TEST_CASES/test_cases.csv` and `TEST_CASES/test_cases.md` (actual fields generated from JUnit) |
| Python, Selenium, Pytest, pytest-html | `SOURCE_CODE/requirements.txt` and `SOURCE_CODE/pytest.ini` |
| Page Object Model | `SOURCE_CODE/pages/` |
| Fixtures, browser lifecycle, parametrization, assertions | `SOURCE_CODE/conftest.py` and `SOURCE_CODE/tests/` |
| Selenium ID, NAME, CSS, and XPath locators | `SOURCE_CODE/pages/login_page.py` and `SOURCE_CODE/pages/inventory_page.py` |
| `get`, browser Back, refresh, click, and key entry | Login/navigation tests and page objects in `SOURCE_CODE/pages/` and `SOURCE_CODE/tests/` |
| Explicit waits and exception handling | `SOURCE_CODE/pages/base_page.py`, `SOURCE_CODE/conftest.py` |
| Automatic screenshots when a test fails | `pytest_runtest_makereport` in `SOURCE_CODE/conftest.py` |
| HTML, JUnit, actual counts, and summary | `TEST_REPORTS/test_report.html`, `TEST_REPORTS/junit.xml`, `TEST_REPORTS/test_summary.json` |
| Defect analysis separate from automation errors | `BUG_REPORTS/bug_reports.md` and `DOCUMENTATION/technical_documentation.md` |
| Accurate special-account behavior | `DOCUMENTATION/account_behavior.md` |
| User and technical documentation | `DOCUMENTATION/user_manual.md` and `DOCUMENTATION/technical_documentation.md` |
| PowerPoint with speaker notes | `PRESENTATION/Lindayao_STQA_Final_Project.pptx` |
| Windows/VS Code/GitHub instructions | Project-root `README.md` |

## Coverage allocation

| Application module | Case IDs |
|---|---|
| Login and Authentication | TC-LOGIN-001–013 |
| Product Inventory | TC-PROD-001–016 |
| Shopping Cart | TC-CART-001–010 |
| Checkout Information | TC-CHK-001–009 |
| Checkout Overview | TC-OVR-001–008 |
| Order Completion and Logout | TC-ORD-001–008 |
