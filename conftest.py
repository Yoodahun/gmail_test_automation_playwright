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
    """
    pytest 실행 옵션에 headless 브라우저 실행 플래그를 추가합니다.

    Args:
        parser (pytest.Parser): pytest 커맨드라인 옵션을 등록하는 파서 객체입니다.

    Returns:
        None: 옵션 등록만 수행하고 값을 반환하지 않습니다.
    """
    parser.addoption("--headless", default=False, action="store_true", help="run chromium in headless mode")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict[str, Any]) -> dict[str, Any]:
    """
    Playwright 브라우저 컨텍스트의 공통 실행 옵션을 설정합니다.

    Args:
        browser_context_args (dict[str, Any]): pytest-playwright가 제공하는 기본 브라우저 컨텍스트 옵션입니다.

    Returns:
        dict[str, Any]: 기본 옵션에 user agent, viewport, locale을 병합한 브라우저 컨텍스트 옵션입니다.
    """
    return {
        **browser_context_args,
        "user_agent": USER_AGENT,
        "viewport": {"width": 1920, "height": 1080},
        "locale": "ko-KR",
    }


@pytest.fixture(scope="function", autouse=True)
def setup_and_teardown(page: Page, request: pytest.FixtureRequest) -> Page:
    """
    각 테스트 시작 전에 Gmail 소개 페이지로 이동하고 테스트 클래스에 Page 객체를 주입합니다.

    Args:
        page (Page): pytest-playwright가 생성한 Playwright 페이지 객체입니다.
        request (pytest.FixtureRequest): 현재 실행 중인 테스트 요청과 테스트 클래스 정보를 담은 pytest 객체입니다.

    Yields:
        Page: Gmail 소개 페이지로 이동한 뒤 테스트에서 사용할 Playwright 페이지 객체입니다.

    Returns:
        Page: fixture yield 값으로 Playwright 페이지 객체를 제공합니다.
    """
    page.goto(GMAIL_ABOUT_URL, wait_until="domcontentloaded")
    if request.cls is not None:
        request.cls.page = page
    yield page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo[None]):
    """
    테스트 실패 시 현재 페이지 전체 스크린샷을 Allure 리포트에 첨부합니다.

    Args:
        item (pytest.Item): 실행된 테스트 케이스의 메타데이터와 클래스 정보를 담은 pytest 객체입니다.
        call (pytest.CallInfo[None]): 테스트 호출 단계의 실행 결과 정보를 담은 pytest 객체입니다.

    Yields:
        None: pytest의 기본 리포트 생성 흐름을 먼저 실행하도록 제어권을 넘깁니다.

    Returns:
        None: 실패한 테스트에 스크린샷을 첨부한 뒤 값을 반환하지 않습니다.
    """
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    page = getattr(item.cls, "page", None)
    if page is None:
        return

    screenshot = page.screenshot(full_page=True)
    allure.attach(screenshot, "Screenshot", attachment_type=AttachmentType.PNG)
