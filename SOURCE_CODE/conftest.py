"""Shared browser fixtures and failure-evidence capture."""

import re
import uuid
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from config.settings import PROJECT_ROOT, Settings
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utilities.test_data import BASE_PASSWORD


@pytest.fixture(scope="session")
def settings() -> Settings:
    return Settings()


@pytest.fixture
def driver(settings: Settings):
    """Create an isolated browser per test and always close it afterward."""
    if settings.browser == "chrome":
        options = ChromeOptions()
        options.add_experimental_option(
            "prefs",
            {
                "credentials_enable_service": False,
                "profile.password_manager_enabled": False,
                "profile.password_manager_leak_detection": False,
            },
        )
        if settings.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-dev-shm-usage")
        browser = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        if settings.headless:
            options.add_argument("-headless")
        browser = webdriver.Firefox(options=options)

    browser.implicitly_wait(0)
    browser.set_page_load_timeout(settings.page_load_timeout)
    browser.set_window_size(1920, 1080)
    yield browser
    browser.quit()


@pytest.fixture
def standard_inventory(driver, settings: Settings) -> InventoryPage:
    login = LoginPage(driver, settings.base_url, settings.wait_timeout)
    login.open()
    login.login("standard_user", BASE_PASSWORD)
    inventory = InventoryPage(driver, settings.wait_timeout)
    inventory.wait_loaded()
    return inventory


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a uniquely named screenshot whenever setup or a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when not in {"setup", "call", "teardown"} or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    worker = item.config.workerinput.get("workerid", "main") if hasattr(
        item.config, "workerinput"
    ) else "main"
    safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid).strip("_")
    screenshot_dir = PROJECT_ROOT / "SCREENSHOTS"
    screenshot_dir.mkdir(parents=True, exist_ok=True)
    screenshot = screenshot_dir / f"{safe_name}_{worker}_{uuid.uuid4().hex[:8]}.png"

    try:
        saved = browser.save_screenshot(str(screenshot))
    except (WebDriverException, OSError) as exc:
        report.sections.append(("Screenshot capture error", str(exc)))
        return

    if not saved:
        report.sections.append(
            ("Screenshot capture error", "WebDriver did not save the screenshot.")
        )
        return

    relative_path = Path("..") / "SCREENSHOTS" / screenshot.name
    report.extras = getattr(report, "extras", [])
    report.extras.append(
        pytest_html.extras.image(
            relative_path.as_posix(),
            name=f"Failure screenshot: {item.name}",
        )
    )
