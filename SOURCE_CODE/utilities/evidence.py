"""Save named screenshots that support successful demonstration scenarios."""

import re
from pathlib import Path

from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import PROJECT_ROOT


def save_evidence(driver: WebDriver, label: str) -> Path:
    safe_label = re.sub(r"[^A-Za-z0-9_.-]+", "_", label).strip("_")
    evidence_dir = PROJECT_ROOT / "SCREENSHOTS"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    destination = evidence_dir / f"evidence_{safe_label}.png"
    if not driver.save_screenshot(str(destination)):
        raise OSError(f"WebDriver did not save evidence screenshot: {destination}")
    return destination
