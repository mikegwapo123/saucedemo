# SauceDemo Automated Testing Framework

**Project:** Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application  
**Prepared by:** Mike A. Lindayao  
**Course:** IT-TESTQUA31 – Testing & Quality Assurance  
**Academic year:** 2025–2026, 3rd Year  
**Section:** BSIT-3B  
**Target:** [SauceDemo](https://www.saucedemo.com/)

## Project purpose

This individual project tests the public SauceDemo training application through a reusable Page Object Model (POM) framework. The suite covers login and authentication, inventory, cart, checkout information, checkout overview, and order completion/logout. It uses Selenium WebDriver, Pytest, explicit waits, data-driven tests, failure screenshots, JUnit XML, and a self-contained HTML report.

The official demo accounts do not all represent identical behavior. `locked_out_user` is expected to be rejected; `performance_glitch_user`, `problem_user`, `error_user`, and `visual_user` are characterization accounts. Their unusual behavior is not automatically classified as a product defect.

## Project layout

```text
SOURCE_CODE/       config/, pages/, tests/, utilities/, conftest.py, pytest.ini, requirements.txt
DOCUMENTATION/     SRS, plan, scenarios, manuals, and actual run summaries
TEST_CASES/        CSV and Markdown test cases with actual execution statuses
TEST_REPORTS/      pytest-html report, JUnit XML, and machine-readable summary
SCREENSHOTS/       Successful demonstration evidence and automatic failure captures
BUG_REPORTS/       Verified application-defect analysis
PRESENTATION/      Final PowerPoint with speaker notes
```

For a page-by-page browser journey and map of the test code, see the [Automation Flow and Code Guide](DOCUMENTATION/automation_flow_guide.md).

## Requirements

- Windows 10/11
- Python 3.10 or later
- Google Chrome
- Internet access to the SauceDemo site and Selenium Manager (first run)
- VS Code (recommended)

Selenium Manager obtains a matching ChromeDriver automatically; no driver path is hard-coded.

## Install and run in PowerShell

From the project directory:

```powershell
cd SOURCE_CODE
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest
```

You can also run `python -m pytest` from the project root. The root `pytest.ini` limits discovery to `SOURCE_CODE/tests`, avoiding collection of the nested duplicate project copy.

To visibly open Chrome and automatically run the full SauceDemo suite, double-click `run_tests.bat` in the project root. The launcher uses the project `.venv`, pauses briefly after each browser action, and pauses at the end so you can review the result.

The default run is headless. To watch the browser:

```powershell
$env:HEADLESS = "0"
python -m pytest
Remove-Item Env:HEADLESS
```

Optional settings:

```powershell
$env:BROWSER = "chrome"          # chrome (default) or firefox
$env:WAIT_TIMEOUT = "25"         # explicit wait in seconds
$env:PAGE_LOAD_TIMEOUT = "40"    # navigation timeout in seconds
$env:SAUCEDEMO_BASE_URL = "https://www.saucedemo.com/"
```

Run a single module or generate fresh actual results:

```powershell
python -m pytest tests\test_login.py
python -m pytest tests\test_inventory.py
python -m utilities.generate_results
python -m utilities.build_presentation
```

`pytest.ini` enables the HTML report and JUnit XML for every normal run. The report is self-contained and is written to `TEST_REPORTS\test_report.html`; JUnit output is written to `TEST_REPORTS\junit.xml`. The results utility updates the documented case statuses and summary files from that XML. Do not edit result counts by hand.

## Evidence and defect handling

- Latest recorded live run: **64 passed, 0 failed, 0 errors, 0 skipped**; see `DOCUMENTATION/test_execution_report.md`.
- Special-account scope and observed behavior are documented in `DOCUMENTATION/account_behavior.md`.
- A unique PNG is captured automatically for every failed setup or test call when a browser session is available.
- The suite also saves three named screenshots of successful login/inventory/order-completion states.
- A Selenium setup or timeout failure is an automation/environment failure until evidence shows the application itself violated an expected behavior.
- `BUG_REPORTS/bug_reports.md` records only issues reproduced with the standard account. Special-account behavior is documented separately.

## GitHub-ready workflow

The project is prepared for a GitHub repository but has **not** been published to a remote repository. After reviewing the results:

```powershell
git init
git add .
git commit -m "Add SauceDemo QA automation final project"
git branch -M main
git remote add origin https://github.com/<your-account>/<your-repository>.git
git push -u origin main
```

Replace the remote URL with a repository you own. Never commit credentials or browser profile data. The SauceDemo training password in the test data is a publicly documented demo credential, not a personal password.

## Submission contents

See `DOCUMENTATION/` for the project overview, SRS, test plan, scenarios, user manual, technical guide, and actual execution/summary reports. The documented test cases, HTML report, JUnit XML, screenshots, verified-defect log, and speaker-noted PowerPoint are in their matching top-level directories.
