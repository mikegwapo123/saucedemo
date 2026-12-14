"""Generate documented case results and summary files from real JUnit XML."""

import csv
import json
import re
import shutil
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

from utilities.test_case_catalog import CASES


PROJECT_ROOT = Path(__file__).resolve().parents[2]
JUNIT_PATH = PROJECT_ROOT / "TEST_REPORTS" / "junit.xml"
RESULTS_JSON = PROJECT_ROOT / "TEST_REPORTS" / "test_summary.json"
CASE_CSV = PROJECT_ROOT / "TEST_CASES" / "test_cases.csv"
CASE_MARKDOWN = PROJECT_ROOT / "TEST_CASES" / "test_cases.md"
EXECUTION_REPORT = PROJECT_ROOT / "DOCUMENTATION" / "test_execution_report.md"
SUMMARY_REPORT = PROJECT_ROOT / "DOCUMENTATION" / "test_summary_report.md"
CASE_ID_PATTERN = re.compile(r"TC[-_]([A-Z]+)[-_](\d{3})")


def parse_junit() -> tuple[dict[str, dict[str, str]], dict[str, int | float]]:
    if not JUNIT_PATH.is_file():
        raise FileNotFoundError(
            f"JUnit results not found at {JUNIT_PATH}. Run pytest before generating results."
        )

    root = ET.parse(JUNIT_PATH).getroot()
    observed: dict[str, dict[str, str]] = {}
    counts = {"total": 0, "passed": 0, "failed": 0, "errors": 0, "skipped": 0}
    for node in root.findall(".//testcase"):
        counts["total"] += 1
        test_name = node.attrib.get("name", "")
        match = CASE_ID_PATTERN.search(test_name)
        if not match:
            raise ValueError(f"JUnit test has no documented case ID: {test_name!r}")
        case_id = f"TC-{match.group(1)}-{match.group(2)}"
        if case_id in observed:
            raise ValueError(f"Duplicate execution result for {case_id}.")

        failure = node.find("failure")
        error = node.find("error")
        skipped = node.find("skipped")
        if failure is not None:
            status = "FAIL"
            detail = (failure.attrib.get("message") or failure.text or "Assertion failed").strip()
            counts["failed"] += 1
        elif error is not None:
            status = "ERROR"
            detail = (error.attrib.get("message") or error.text or "Test execution error").strip()
            counts["errors"] += 1
        elif skipped is not None:
            status = "SKIP"
            detail = (skipped.attrib.get("message") or skipped.text or "Skipped by Pytest").strip()
            counts["skipped"] += 1
        else:
            status = "PASS"
            detail = "Observed behavior matched the expected result."
            counts["passed"] += 1
        observed[case_id] = {"status": status, "actual": detail}

    counts["duration_seconds"] = round(
        sum(float(node.attrib.get("time", "0")) for node in root.findall(".//testcase")),
        3,
    )
    return observed, counts


def write_case_files(observed: dict[str, dict[str, str]]) -> None:
    fields = [
        "Test Case ID",
        "Module",
        "Test Scenario",
        "Preconditions",
        "Test Data",
        "Test Steps",
        "Expected Result",
        "Actual Result",
        "Status",
        "Remarks",
    ]
    rows = []
    missing = []
    for record in CASES:
        result = observed.get(record["test_case_id"])
        if result is None:
            missing.append(record["test_case_id"])
            continue
        rows.append(
            {
                "Test Case ID": record["test_case_id"],
                "Module": record["module"],
                "Test Scenario": record["scenario"],
                "Preconditions": record["preconditions"],
                "Test Data": record["test_data"],
                "Test Steps": record["steps"],
                "Expected Result": record["expected"],
                "Actual Result": result["actual"],
                "Status": result["status"],
                "Remarks": (
                    "Review against the raw pytest/JUnit report."
                    if result["status"] in {"FAIL", "ERROR", "SKIP"}
                    else "Executed against the live SauceDemo site."
                ),
            }
        )
    unexpected = sorted(set(observed) - {record["test_case_id"] for record in CASES})
    if missing or unexpected:
        raise ValueError(
            f"Case catalog mismatch. Missing results: {missing}; unexpected IDs: {unexpected}"
        )

    CASE_CSV.parent.mkdir(parents=True, exist_ok=True)
    with CASE_CSV.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# Executed Test Cases",
        "",
        "Each actual result and status below is generated from the recorded JUnit XML; "
        "a failed automation assertion is not automatically an application defect.",
        "",
    ]
    for module in dict.fromkeys(record["module"] for record in CASES):
        lines.extend([f"## {module}", "", "| ID | Scenario | Expected result | Actual result | Status |", "|---|---|---|---|---|"])
        for row in rows:
            if row["Module"] != module:
                continue
            actual = row["Actual Result"].replace("|", "\\|").replace("\n", " ")
            expected = row["Expected Result"].replace("|", "\\|")
            scenario = row["Test Scenario"].replace("|", "\\|")
            lines.append(
                f"| {row['Test Case ID']} | {scenario} | {expected} | {actual} | {row['Status']} |"
            )
        lines.append("")
    CASE_MARKDOWN.write_text("\n".join(lines), encoding="utf-8")


def write_summary_files(counts: dict[str, int | float]) -> None:
    executed = int(counts["total"])
    passed = int(counts["passed"])
    non_skipped = executed - int(counts["skipped"])
    pass_rate = round((passed / non_skipped) * 100, 2) if non_skipped else 0.0
    timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
    firefox_paths = (
        Path(r"C:\Program Files\Mozilla Firefox\firefox.exe"),
        Path(r"C:\Program Files (x86)\Mozilla Firefox\firefox.exe"),
    )
    firefox_available = bool(shutil.which("firefox")) or any(
        path.is_file() for path in firefox_paths
    )
    cross_browser_note = (
        "Firefox was detected but was not run; only Chrome results are reported."
        if firefox_available
        else "Firefox was not detected; only Chrome was run."
    )
    summary = {
        "execution_timestamp": timestamp,
        "test_cases": len(CASES),
        **counts,
        "pass_rate_percent_excluding_skipped": pass_rate,
        "target": "https://www.saucedemo.com/",
        "browser": "Chrome (Selenium WebDriver)",
        "cross_browser_note": cross_browser_note,
    }
    RESULTS_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    execution = [
        "# Test Execution Report",
        "",
        f"- **Execution time:** {timestamp}",
        "- **Target:** https://www.saucedemo.com/",
        "- **Browser:** Chrome through Selenium WebDriver",
        f"- **Cross-browser note:** {cross_browser_note}",
        "- **Source of truth:** `TEST_REPORTS/junit.xml` and `TEST_REPORTS/test_report.html`",
        f"- **Collected documented cases:** {len(CASES)}",
        f"- **Executed tests:** {executed}",
        f"- **Passed:** {passed}",
        f"- **Failed:** {counts['failed']}",
        f"- **Errors:** {counts['errors']}",
        f"- **Skipped:** {counts['skipped']}",
        f"- **Duration:** {counts['duration_seconds']} seconds",
        "",
        "Results are taken from the actual Pytest JUnit output. A setup/driver error is reported as an automation error, not as an application defect. Screenshots are saved for test failures when WebDriver is available.",
        "",
        "## Artifacts",
        "",
        "- HTML report: `TEST_REPORTS/test_report.html`",
        "- Machine-readable results: `TEST_REPORTS/junit.xml` and `TEST_REPORTS/test_summary.json`",
        "- Test case actual results: `TEST_CASES/test_cases.csv` and `TEST_CASES/test_cases.md`",
        "- Screenshot evidence: `SCREENSHOTS/`",
    ]
    EXECUTION_REPORT.write_text("\n".join(execution), encoding="utf-8")

    summary_lines = [
        "# Test Summary Report",
        "",
        f"- **Test cases executed:** {executed}",
        f"- **Passed:** {passed}",
        f"- **Failed:** {counts['failed']}",
        f"- **Errors:** {counts['errors']}",
        f"- **Skipped:** {counts['skipped']}",
        f"- **Pass rate (skips excluded):** {pass_rate}%",
        f"- **Execution duration:** {counts['duration_seconds']} seconds",
        "",
        "## Interpretation",
        "",
        "The figures above are generated from the actual JUnit report. Failures are reviewed individually before any item is recorded as a product defect. Special SauceDemo accounts intentionally demonstrate non-standard behavior and are reported separately from the standard account.",
        "",
        "## Recommendations",
        "",
        "1. Re-run the suite before submission if the public demo site or browser version changes.",
        "2. Investigate each failure using the HTML report and matching screenshot before assigning defect severity.",
        "3. Retain the JUnit XML so the CSV case status can be regenerated with `python utilities/generate_results.py`.",
    ]
    SUMMARY_REPORT.write_text("\n".join(summary_lines), encoding="utf-8")


def main() -> None:
    observed, counts = parse_junit()
    write_case_files(observed)
    write_summary_files(counts)
    print(
        "Generated results for "
        f"{counts['total']} tests: {counts['passed']} passed, "
        f"{counts['failed']} failed, {counts['errors']} errors, "
        f"{counts['skipped']} skipped."
    )


if __name__ == "__main__":
    main()
