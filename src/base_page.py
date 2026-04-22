from __future__ import annotations

from playwright.sync_api import Locator, Page, TimeoutError as PlaywrightTimeoutError

from src.utils import logger_factory


LocatorSpec = tuple[str, str] | str


class BasePage:
    """
    Playwright 기반 페이지 객체의 공통 기능을 제공합니다.
    """

    def __init__(self, driver: Page):
        self.page = driver
        self.driver = driver
        self.logger = logger_factory(type(self).__name__)
        self._timeout_ms = 10_000

    def _locator(self, locator: LocatorSpec) -> Locator:
        return self.page.locator(self._to_selector(locator))

    def _find_element(self, locator: LocatorSpec) -> Locator:
        return self._locator(locator).first

    def _find_elements(self, locator: LocatorSpec) -> list[Locator]:
        return self._locator(locator).all()

    def _find_element_for_wait(self, locator: LocatorSpec) -> Locator:
        found = self._find_element(locator)
        found.wait_for(state="visible", timeout=self._timeout_ms)
        return found

    def _find_elements_for_wait(self, locator: LocatorSpec) -> list[Locator]:
        found = self._find_element_for_wait(locator)
        elements = self._find_elements(locator)
        if elements:
            return [element for element in elements if element.is_visible()]
        return [found]

    def _get_text(self, locator: LocatorSpec) -> str:
        text = self._find_element_for_wait(locator).inner_text()
        self.logger.info("text : %s", text)
        return text

    def _input(self, locator: LocatorSpec, text: str, force: bool = False) -> None:
        if force:
            self._find_element(locator).fill(text, force=True, timeout=self._timeout_ms)
            return
        self._find_element_for_wait(locator).fill(text)

    def _click(self, locator: LocatorSpec, force: bool = False) -> None:
        self._find_element_for_wait(locator).click(force=force)

    def _is_visible(self, locator: LocatorSpec) -> bool:
        try:
            return self._find_element_for_wait(locator).is_visible()
        except PlaywrightTimeoutError:
            return False

    def _get_select_tag_element(self, locator: LocatorSpec) -> Locator:
        return self._find_element_for_wait(locator)

    def _to_selector(self, locator: LocatorSpec) -> str:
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
        if "'" not in value:
            return f"'{value}'"
        if '"' not in value:
            return f'"{value}"'

        parts = value.split("'")
        return "concat(" + ", \"'\", ".join(f"'{part}'" for part in parts) + ")"
