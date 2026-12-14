# User Manual

## 1. Prerequisites

Install Python 3.10 or later and Google Chrome on Windows. Internet access is needed for SauceDemo and for Selenium Manager to obtain a compatible driver on first use. VS Code is recommended but not required.

## 2. Open the project

1. Extract the submitted ZIP.
2. Open the extracted `LINDAYAO_2025-2026_3RD_YEAR_BSIT-3B_STQA_FINAL_PROJECT` folder in VS Code.
3. Open a PowerShell terminal in `SOURCE_CODE`.

## 3. Install dependencies

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use the venv interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest
```

## 4. Run all tests

```powershell
python -m pytest
```

To see a browser window instead of headless Chrome:

```powershell
$env:HEADLESS = "0"
python -m pytest
Remove-Item Env:HEADLESS
```

Run one module:

```powershell
python -m pytest tests\test_login.py
python -m pytest tests\test_inventory.py
```

## 5. Read the results

- Open `TEST_REPORTS\test_report.html` in a browser for the formatted run report.
- `TEST_REPORTS\junit.xml` is the machine-readable source of truth.
- `TEST_REPORTS\test_summary.json` contains counts and pass rate.
- `TEST_CASES\test_cases.csv` and `test_cases.md` include expected and actual results.
- Failure screenshots are placed in `SCREENSHOTS`; successful demonstration screenshots are also included.
- `BUG_REPORTS\bug_reports.md` contains only verified issues or explicitly states that no standard-account defect was confirmed.

After a new run, regenerate case status documents from the JUnit output:

```powershell
python -m utilities.generate_results
```

After results are generated, rebuild the PowerPoint and its speaker notes with:

```powershell
python -m utilities.build_presentation
```

## 6. Test accounts

All six usernames and the public training password `secret_sauce` are in `utilities/test_data.py`. Use only the shared SauceDemo practice site. The special accounts are intentionally different; see the technical documentation and defect log before interpreting their behavior.

## 7. Troubleshooting

- **ChromeDriver startup error:** Update Chrome and rerun with internet access so Selenium Manager can resolve the matching driver.
- **Timeout/network error:** Verify `https://www.saucedemo.com/` is reachable; this is an environment failure until the app itself is shown to be at fault.
- **Slow account:** The performance-glitch account has an extended explicit wait; do not add `time.sleep()`.
- **Missing report:** Run Pytest from `SOURCE_CODE`, where `pytest.ini` is loaded, and ensure the top-level `TEST_REPORTS` folder exists.
