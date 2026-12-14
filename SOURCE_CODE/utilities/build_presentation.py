"""Build the final-project PowerPoint and include speaker notes on every slide."""

import json
from collections import Counter
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

from utilities.test_case_catalog import CASES


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SUMMARY_PATH = PROJECT_ROOT / "TEST_REPORTS" / "test_summary.json"
OUTPUT_PATH = PROJECT_ROOT / "PRESENTATION" / "Lindayao_STQA_Final_Project.pptx"

NAVY = RGBColor(20, 33, 61)
BLUE = RGBColor(32, 88, 161)
CYAN = RGBColor(48, 180, 190)
INK = RGBColor(38, 48, 64)
PALE = RGBColor(238, 244, 250)
WHITE = RGBColor(255, 255, 255)
MUTED = RGBColor(103, 116, 132)


def add_text(slide, left, top, width, height, text, size, color=INK, bold=False):
    shape = slide.shapes.add_textbox(left, top, width, height)
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.04)
    frame.margin_right = Inches(0.04)
    frame.margin_top = Inches(0.02)
    frame.margin_bottom = Inches(0.02)
    paragraph = frame.paragraphs[0]
    paragraph.text = text
    paragraph.font.name = "Aptos"
    paragraph.font.size = Pt(size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = color
    return shape


def add_bullet_list(slide, left, top, width, height, bullets, size=21):
    shape = slide.shapes.add_textbox(left, top, width, height)
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.08)
    frame.margin_right = Inches(0.05)
    frame.margin_top = Inches(0.03)
    for index, value in enumerate(bullets):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = value
        paragraph.level = 0
        paragraph.font.name = "Aptos"
        paragraph.font.size = Pt(size)
        paragraph.font.color.rgb = INK
        paragraph.space_after = Pt(11)
    return shape


def add_base_slide(prs, title, notes, slide_number):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background.fill
    background.solid()
    background.fore_color.rgb = WHITE
    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.16)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = CYAN
    bar.line.fill.background()
    add_text(slide, Inches(0.62), Inches(0.38), Inches(12.05), Inches(0.72), title, 30, NAVY, True)
    add_text(
        slide,
        Inches(0.65),
        Inches(7.14),
        Inches(11.9),
        Inches(0.2),
        f"IT-TESTQUA31  |  Mike A. Lindayao  |  {slide_number:02d}",
        9,
        MUTED,
    )
    slide.notes_slide.notes_text_frame.text = notes
    return slide


def add_metric(slide, left, top, label, value, accent=BLUE):
    box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(2.4), Inches(1.2)
    )
    box.fill.solid()
    box.fill.fore_color.rgb = PALE
    box.line.color.rgb = accent
    box.text_frame.clear()
    box.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = box.text_frame.paragraphs[0]
    p.text = str(value)
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Aptos Display"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = accent
    q = box.text_frame.add_paragraph()
    q.text = label
    q.alignment = PP_ALIGN.CENTER
    q.font.name = "Aptos"
    q.font.size = Pt(11)
    q.font.color.rgb = INK
    return box


def build() -> Path:
    if not SUMMARY_PATH.is_file():
        raise FileNotFoundError(
            "Run Pytest and utilities/generate_results.py before creating the final deck."
        )
    summary = json.loads(SUMMARY_PATH.read_text(encoding="utf-8"))
    module_counts = Counter(case["module"] for case in CASES)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = NAVY
    accent = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.78), Inches(0.85), Inches(0.18), Inches(5.75)
    )
    accent.fill.solid()
    accent.fill.fore_color.rgb = CYAN
    accent.line.fill.background()
    add_text(
        slide,
        Inches(1.35),
        Inches(1.12),
        Inches(10.8),
        Inches(2.45),
        "Automated Software Testing\nFramework for SauceDemo",
        36,
        WHITE,
        True,
    )
    add_text(
        slide,
        Inches(1.38),
        Inches(3.75),
        Inches(10.75),
        Inches(0.9),
        "Python  |  Pytest  |  Selenium WebDriver  |  Page Object Model",
        21,
        CYAN,
        True,
    )
    add_text(
        slide,
        Inches(1.4),
        Inches(5.25),
        Inches(10.5),
        Inches(1.05),
        "Mike A. Lindayao\nIT-TESTQUA31  •  2025–2026  •  3rd Year  •  BSIT-3B",
        17,
        WHITE,
    )
    slide.notes_slide.notes_text_frame.text = (
        "Opening: This presentation explains my SauceDemo automation final project. "
        "The solution follows the instructor's requirements: Python, Pytest, Selenium, "
        "Page Object Model, 50 or more cases, real execution evidence, and complete QA documentation."
    )

    slide = add_base_slide(
        prs,
        "Purpose and Learning Objectives",
        "Explain that the goal is to demonstrate the complete testing lifecycle rather than simply automate clicks. "
        "The assertions compare observable application behavior with documented expected results.",
        2,
    )
    add_bullet_list(
        slide,
        Inches(0.95),
        Inches(1.55),
        Inches(11.25),
        Inches(4.9),
        [
            "Evaluate the public SauceDemo shopping flow through repeatable browser tests.",
            "Apply functional, positive, negative, UI, boundary, and regression techniques.",
            "Use page objects, fixtures, parametrization, assertions, and explicit waits.",
            "Produce traceable results, screenshots, and evidence-based defect analysis.",
        ],
    )

    slide = add_base_slide(
        prs,
        "System Under Test and Test Accounts",
        "SauceDemo is a deliberately simplified training storefront. The test project uses the public demo credentials only. "
        "The locked-out account should be rejected; the other special accounts are intentionally non-identical and are characterized separately.",
        3,
    )
    add_bullet_list(
        slide,
        Inches(0.95),
        Inches(1.55),
        Inches(11.3),
        Inches(4.85),
        [
            "Target: https://www.saucedemo.com/ — login, inventory, cart, checkout, order confirmation.",
            "standard_user: expected baseline shopping account.",
            "locked_out_user: login rejection is expected behavior.",
            "problem_user, performance_glitch_user, error_user, visual_user: anomaly/performance characterization accounts.",
            "No personal customer data or real payment information is entered.",
        ],
        19,
    )

    slide = add_base_slide(
        prs,
        "Six-Module Coverage",
        "Walk through the six module groups from the instructor's project guidelines. The exact case steps, data, and outcomes are included in the CSV and Markdown test case register.",
        4,
    )
    for index, (module, count) in enumerate(module_counts.items()):
        left = Inches(0.9 + (index % 3) * 4.0)
        top = Inches(1.8 + (index // 3) * 2.15)
        add_metric(slide, left, top, module, count, CYAN if count < 10 else BLUE)

    slide = add_base_slide(
        prs,
        "Framework Architecture",
        "Describe the separation of concerns: Pytest owns execution and assertions, page objects own UI locators and actions, fixtures own browser lifecycle, and utilities own reusable data/reporting.",
        5,
    )
    boxes = [
        ("Pytest Tests", Inches(0.9), Inches(2.1), Inches(2.4)),
        ("Fixtures\nWebDriver", Inches(3.8), Inches(2.1), Inches(2.4)),
        ("Page Objects\nPOM", Inches(6.7), Inches(2.1), Inches(2.4)),
        ("SauceDemo\nWeb UI", Inches(9.6), Inches(2.1), Inches(2.4)),
    ]
    for label, left, top, width in boxes:
        shape = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(1.3)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = PALE
        shape.line.color.rgb = BLUE
        shape.text_frame.text = label
        shape.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        for paragraph in shape.text_frame.paragraphs:
            paragraph.alignment = PP_ALIGN.CENTER
            paragraph.font.name = "Aptos"
            paragraph.font.size = Pt(18)
            paragraph.font.bold = True
            paragraph.font.color.rgb = NAVY
    add_text(
        slide,
        Inches(1.35),
        Inches(4.1),
        Inches(10.5),
        Inches(1.2),
        "Utilities provide test data, checkout journeys, Decimal-based price parsing, evidence capture, and result generation.",
        20,
        INK,
    )

    slide = add_base_slide(
        prs,
        "Reliable Automation Practices",
        "Point out that the browser is isolated for each test. Explicit waits are used for page readiness, visibility, clickability, and route changes. There are no fixed sleep calls.",
        6,
    )
    add_bullet_list(
        slide,
        Inches(0.95),
        Inches(1.55),
        Inches(11.25),
        Inches(4.8),
        [
            "Page Object Model isolates selectors and reusable actions.",
            "WebDriverWait and expected conditions synchronize asynchronous UI behavior.",
            "Parameterized cases keep variations separately identifiable by test ID.",
            "Failure hook saves uniquely named screenshots and links them to the HTML report.",
            "Selenium setup errors are not mislabeled as application defects.",
        ],
        19,
    )

    slide = add_base_slide(
        prs,
        "Test Design and Traceability",
        "The live Pytest run is mapped back to the catalog by TC IDs. The JUnit XML is the source from which the actual test-case statuses and summary are regenerated.",
        7,
    )
    add_bullet_list(
        slide,
        Inches(0.95),
        Inches(1.55),
        Inches(11.4),
        Inches(4.8),
        [
            f"Documented and automated cases: {len(CASES)}.",
            "Positive and negative login validation, including a locked account.",
            "Sorting, product details, cart operations, checkout validation, and order flow.",
            "Boundary data uses alphanumeric postal codes and 50-character names.",
            "Expected, actual, status, and remarks are retained per case.",
        ],
    )

    slide = add_base_slide(
        prs,
        "Actual Execution Results",
        "Present only the captured run results. The counts come from the JUnit output; a failure is reviewed for its cause before any bug is reported.",
        8,
    )
    add_metric(slide, Inches(0.95), Inches(2.0), "Executed", summary["total"])
    add_metric(slide, Inches(3.75), Inches(2.0), "Passed", summary["passed"], CYAN)
    add_metric(slide, Inches(6.55), Inches(2.0), "Failed / errors", f"{summary['failed']} / {summary['errors']}", RGBColor(187, 74, 74))
    add_metric(slide, Inches(9.35), Inches(2.0), "Pass rate", f"{summary['pass_rate_percent_excluding_skipped']}%")
    add_text(
        slide,
        Inches(1.0),
        Inches(4.0),
        Inches(10.8),
        Inches(1.3),
        f"Skipped: {summary['skipped']}   |   Duration: {summary['duration_seconds']} seconds\nExecution time: {summary['execution_timestamp']}",
        17,
        INK,
    )

    slide = add_base_slide(
        prs,
        "Screenshot Evidence",
        "Use this slide to show the actual completed-order screenshot captured by a passing live test. The automatic failure capture mechanism is separate and runs only on failed tests.",
        9,
    )
    evidence = PROJECT_ROOT / "SCREENSHOTS" / "evidence_TC_ORD_002_order_confirmation.png"
    if evidence.is_file():
        slide.shapes.add_picture(
            str(evidence), Inches(0.9), Inches(1.45), width=Inches(8.9)
        )
        add_text(
            slide,
            Inches(10.0),
            Inches(2.2),
            Inches(2.25),
            Inches(2.3),
            "Captured from the completed-order flow during the recorded Pytest run.",
            17,
            INK,
        )
    else:
        add_text(
            slide,
            Inches(1.0),
            Inches(1.8),
            Inches(10.5),
            Inches(2.0),
            "No completed-order evidence image was available at deck-build time. Re-run Pytest before submission.",
            20,
            INK,
        )

    slide = add_base_slide(
        prs,
        "Defect Triage and Account Behavior",
        "Explain that official special accounts are designed to behave unusually. Their behavior is not a defect unless it violates a separately documented standard-account expectation. Read the verified-defect log and distinguish application bugs from tool/setup failures.",
        10,
    )
    add_bullet_list(
        slide,
        Inches(0.95),
        Inches(1.55),
        Inches(11.2),
        Inches(4.8),
        [
            "The locked-out account's rejection is expected and is not filed as a defect.",
            "Special-account anomalies are documented as test-account characteristics.",
            "An HTML/JUnit failure is evidence for investigation, not automatic defect proof.",
            "Only reproducible standard-user behavior is eligible for a product bug report.",
        ],
        19,
    )

    slide = add_base_slide(
        prs,
        "Demo and Reproduction Steps",
        "Demonstrate the project in VS Code: show the page classes and fixture, run the focused login tests, run the complete suite, open the HTML report, and point to a matching screenshot and case ID.",
        11,
    )
    add_bullet_list(
        slide,
        Inches(0.95),
        Inches(1.55),
        Inches(11.25),
        Inches(4.7),
        [
            "Create/activate the Python virtual environment and install requirements.",
            "Run `python -m pytest tests\\test_login.py` to demonstrate positive and negative authentication.",
            "Run `python -m pytest` for all cases and allow Selenium Manager to resolve ChromeDriver.",
            "Open `TEST_REPORTS\\test_report.html`; compare results with JUnit and test-case CSV.",
            "Review screenshots and the verified-defect analysis.",
        ],
        18,
    )

    slide = add_base_slide(
        prs,
        "Recommendations and Conclusion",
        "Conclude with the key QA practice: preserve traceability and report evidence accurately. The public demo may evolve, so rerun and review before submission or reuse.",
        12,
    )
    add_bullet_list(
        slide,
        Inches(0.95),
        Inches(1.55),
        Inches(11.3),
        Inches(4.7),
        [
            "Keep the public demo and browser version in mind when comparing future runs.",
            "Investigate failures using their case IDs, HTML/JUnit details, and screenshots.",
            "Extend cases for any newly observed regression while preserving the POM boundary.",
            "Commit only reviewed files; never publish personal credentials or browser data.",
            "The project demonstrates planning, implementation, execution, evidence, and reporting.",
        ],
        19,
    )

    slide = add_base_slide(
        prs,
        "Questions",
        "Invite questions about the testing design, case traceability, POM classes, screenshots, actual results, or the difference between special-account behavior and a verified defect.",
        13,
    )
    add_text(slide, Inches(1.0), Inches(2.3), Inches(10.8), Inches(1.2), "Thank you", 38, BLUE, True)
    add_text(slide, Inches(1.0), Inches(3.6), Inches(10.8), Inches(1.0), "Questions and discussion", 26, INK)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUTPUT_PATH)
    return OUTPUT_PATH


if __name__ == "__main__":
    print(build())
