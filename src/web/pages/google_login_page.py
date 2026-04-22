from playwright.sync_api import Page

from src.base_page import BasePage
from src.web.locators.google_login_page_locator import GoogleLoginPageLocator


class GoogleLoginPage(BasePage):
    """
    구글 로그인 페이지입니다.
    """

    def __init__(self, driver: Page, platform: str = "web"):
        super().__init__(driver)
        self.platform = platform
        self.locator = GoogleLoginPageLocator()

    def check_login_page_elements(self) -> bool:
        self.logger.info(self.platform)
        header_text = self._get_text(self.locator.LOGIN_PAGE_HEADER_TEXT)
        self.logger.info(header_text)
        return header_text == "로그인" and self._is_visible(self.locator.CREATE_ACCOUNT_BUTTON)

    def click_create_personal_account_button(self):
        self._click(self.locator.CREATE_ACCOUNT_BUTTON)
        self._click(self.locator.CREATE_ACCOUNT_OPTION_PERSONAL)
