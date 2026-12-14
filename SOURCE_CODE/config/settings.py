"""Environment-backed settings for the SauceDemo test framework."""

import os
from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _environment_flag(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("SAUCEDEMO_BASE_URL", "https://www.saucedemo.com/")
    browser: str = os.getenv("BROWSER", "chrome").strip().lower()
    headless: bool = _environment_flag("HEADLESS", True)
    wait_timeout: int = int(os.getenv("WAIT_TIMEOUT", "20"))
    page_load_timeout: int = int(os.getenv("PAGE_LOAD_TIMEOUT", "35"))

    def __post_init__(self) -> None:
        if self.browser not in {"chrome", "firefox"}:
            raise ValueError("BROWSER must be either 'chrome' or 'firefox'.")
        if self.wait_timeout < 1:
            raise ValueError("WAIT_TIMEOUT must be a positive integer.")
        if self.page_load_timeout < 1:
            raise ValueError("PAGE_LOAD_TIMEOUT must be a positive integer.")
        if not self.base_url.startswith(("http://", "https://")):
            raise ValueError("SAUCEDEMO_BASE_URL must be an HTTP(S) URL.")
