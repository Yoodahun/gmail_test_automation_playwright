from playwright.sync_api import Page

from src.base_page import BasePage
from src.web.locators.gmail_home_page_locator import GmailHomePageLocator


class GmailHomePage(BasePage):
    """
    Web Gmail 홈페이지에서 구글 로그인 페이지로 이동하는 클래스입니다.
    """

    def __init__(self, driver: Page):
        super().__init__(driver)
        self.locator = GmailHomePageLocator()

    def check_home_image_is_displayed(self) -> bool:
        return self._is_visible(self.locator.HOME_IMAGE)

    def click_login_button(self):
        self._accept_cookie_if_present()
        with self.page.expect_popup() as popup_info:
            self._click(self.locator.LOGIN_BUTTON)
        self.page = popup_info.value
        self.driver = self.page
        self.page.wait_for_load_state("domcontentloaded")

    def go_to_google_login_home(self):
        self.click_login_button()

    def _accept_cookie_if_present(self):
        buttons = self._find_elements(self.locator.COOKIE_ACCEPT_BUTTON)
        for button in buttons:
            if button.is_visible():
                button.click()
                break
