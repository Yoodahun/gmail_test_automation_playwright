from typing import Any

import allure
import pytest
from allure_commons.types import AttachmentType
from playwright.sync_api import Page


GMAIL_ABOUT_URL = "https://www.google.com/intl/ko/gmail/about/"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/117.0.0.0 Safari/537.36"
)


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--headless", default=False, action="store_true", help="run chromium in headless mode")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict[str, Any]) -> dict[str, Any]:
    return {
        **browser_context_args,
        "user_agent": USER_AGENT,
        "viewport": {"width": 1920, "height": 1080},
        "locale": "ko-KR",
    }


@pytest.fixture(scope="function", autouse=True)
def setup_and_teardown(page: Page, request: pytest.FixtureRequest) -> Page:
    page.goto(GMAIL_ABOUT_URL, wait_until="domcontentloaded")
    if request.cls is not None:
        request.cls.page = page
    yield page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[None]):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    page = getattr(item.cls, "page", None)
    if page is None:
        return

    screenshot = page.screenshot(full_page=True)
    allure.attach(screenshot, "Screenshot", attachment_type=AttachmentType.PNG)
