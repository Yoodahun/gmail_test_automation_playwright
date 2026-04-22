from __future__ import annotations

from playwright.sync_api import Locator, Page, TimeoutError as PlaywrightTimeoutError

from src.utils import logger_factory


LocatorSpec = tuple[str, str] | str


class BasePage:
    """
    Playwright 기반 페이지 객체의 공통 기능을 제공합니다.
    """

    def __init__(self, driver: Page):
        """
        BasePage 인스턴스를 생성하고 공통 Playwright Page, logger, timeout 값을 초기화합니다.

        Args:
            driver (Page): 페이지 조작에 사용할 Playwright Page 객체입니다.

        Returns:
            None: 인스턴스 초기화만 수행하고 값을 반환하지 않습니다.
        """
        self.page = driver
        self.driver = driver
        self.logger = logger_factory(type(self).__name__)
        self._timeout_ms = 10_000

    def _locator(self, locator: LocatorSpec) -> Locator:
        """
        프로젝트 locator 표현을 Playwright Locator 객체로 변환합니다.

        Args:
            locator (LocatorSpec): 문자열 selector 또는 Selenium 스타일의 (by, value) tuple locator입니다.

        Returns:
            Locator: 변환된 selector로 생성한 Playwright Locator 객체입니다.
        """
        return self.page.locator(self._to_selector(locator))

    def _find_element(self, locator: LocatorSpec) -> Locator:
        """
        locator에 매칭되는 첫 번째 요소를 반환합니다.

        Args:
            locator (LocatorSpec): 찾을 요소를 나타내는 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            Locator: 매칭된 요소 목록 중 첫 번째 Playwright Locator 객체입니다.
        """
        return self._locator(locator).first

    def _find_elements(self, locator: LocatorSpec) -> list[Locator]:
        """
        locator에 매칭되는 모든 요소를 리스트로 반환합니다.

        Args:
            locator (LocatorSpec): 찾을 요소들을 나타내는 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            list[Locator]: 매칭된 모든 Playwright Locator 객체 목록입니다.
        """
        return self._locator(locator).all()

    def _find_element_for_wait(self, locator: LocatorSpec) -> Locator:
        """
        locator에 매칭되는 첫 번째 요소가 보일 때까지 기다린 뒤 반환합니다.

        Args:
            locator (LocatorSpec): 대기할 요소를 나타내는 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            Locator: visible 상태가 된 첫 번째 Playwright Locator 객체입니다.
        """
        found = self._find_element(locator)
        found.wait_for(state="visible", timeout=self._timeout_ms)
        return found

    def _find_elements_for_wait(self, locator: LocatorSpec) -> list[Locator]:
        """
        locator에 매칭되는 요소가 보일 때까지 기다리고 visible 요소 목록을 반환합니다.

        Args:
            locator (LocatorSpec): 대기할 요소들을 나타내는 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            list[Locator]: visible 상태인 Playwright Locator 객체 목록입니다.
        """
        found = self._find_element_for_wait(locator)
        elements = self._find_elements(locator)
        if elements:
            return [element for element in elements if element.is_visible()]
        return [found]

    def _get_text(self, locator: LocatorSpec) -> str:
        """
        locator에 매칭되는 첫 번째 visible 요소의 inner text를 조회합니다.

        Args:
            locator (LocatorSpec): 텍스트를 조회할 요소의 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            str: 조회한 요소의 inner text 값입니다.
        """
        text = self._find_element_for_wait(locator).inner_text()
        self.logger.info("text : %s", text)
        return text

    def _input(self, locator: LocatorSpec, text: str, force: bool = False) -> None:
        """
        locator에 매칭되는 입력 필드에 문자열 값을 입력합니다.

        Args:
            locator (LocatorSpec): 입력 대상 요소의 문자열 selector 또는 (by, value) tuple locator입니다.
            text (str): 입력 필드에 채울 문자열 값입니다.
            force (bool): True이면 visible 대기 없이 Playwright force 옵션으로 값을 입력합니다.

        Returns:
            None: 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        if force:
            self._find_element(locator).fill(text, force=True, timeout=self._timeout_ms)
            return
        self._find_element_for_wait(locator).fill(text)

    def _click(self, locator: LocatorSpec, force: bool = False) -> None:
        """
        locator에 매칭되는 첫 번째 visible 요소를 클릭합니다.

        Args:
            locator (LocatorSpec): 클릭 대상 요소의 문자열 selector 또는 (by, value) tuple locator입니다.
            force (bool): True이면 Playwright force 옵션으로 클릭합니다.

        Returns:
            None: 클릭 동작만 수행하고 값을 반환하지 않습니다.
        """
        self._find_element_for_wait(locator).click(force=force)

    def _is_visible(self, locator: LocatorSpec) -> bool:
        """
        locator에 매칭되는 요소가 visible 상태인지 확인합니다.

        Args:
            locator (LocatorSpec): 표시 여부를 확인할 요소의 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            bool: 요소가 timeout 안에 visible 상태가 되면 True, 그렇지 않으면 False입니다.
        """
        try:
            return self._find_element_for_wait(locator).is_visible()
        except PlaywrightTimeoutError:
            return False

    def _get_select_tag_element(self, locator: LocatorSpec) -> Locator:
        """
        select/dropdown 계열 요소가 visible 상태가 될 때까지 기다린 뒤 반환합니다.

        Args:
            locator (LocatorSpec): 조회할 select/dropdown 요소의 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            Locator: visible 상태가 된 Playwright Locator 객체입니다.
        """
        return self._find_element_for_wait(locator)

    def _to_selector(self, locator: LocatorSpec) -> str:
        """
        문자열 또는 Selenium 스타일 locator tuple을 Playwright selector 문자열로 변환합니다.

        Args:
            locator (LocatorSpec): 문자열 selector 또는 (by, value) tuple locator입니다.

        Returns:
            str: Playwright에서 사용할 수 있는 selector 문자열입니다.
        """
        if isinstance(locator, str):
            return locator

        by, value = locator
        by = by.lower()

        if by in {"id"}:
            return f"xpath=//*[@id={self._xpath_literal(value)}]"
        if by in {"name"}:
            return f"xpath=//*[@name={self._xpath_literal(value)}]"
        if by in {"xpath"}:
            return f"xpath={value}"
        if by in {"tag name"}:
            return value
        if by in {"css selector", "css"}:
            return value
        return value

    def _xpath_literal(self, value: str) -> str:
        """
        XPath 표현식 안에서 안전하게 사용할 수 있는 문자열 literal을 생성합니다.

        Args:
            value (str): XPath literal로 변환할 원본 문자열입니다.

        Returns:
            str: 작은따옴표, 큰따옴표, concat 표현식 중 하나로 감싼 XPath 문자열 literal입니다.
        """
        if "'" not in value:
            return f"'{value}'"
        if '"' not in value:
            return f'"{value}"'

        parts = value.split("'")
        return "concat(" + ", \"'\", ".join(f"'{part}'" for part in parts) + ")"
