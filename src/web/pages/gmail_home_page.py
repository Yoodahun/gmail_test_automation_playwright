from playwright.sync_api import Page

from src.base_page import BasePage
from src.web.locators.gmail_home_page_locator import GmailHomePageLocator


class GmailHomePage(BasePage):
    """
    Web Gmail 홈페이지에서 구글 로그인 페이지로 이동하는 클래스입니다.
    """

    def __init__(self, driver: Page):
        """
        Gmail 홈 페이지 객체를 생성하고 페이지 전용 locator를 초기화합니다.

        Args:
            driver (Page): Gmail 홈 화면을 조작할 Playwright Page 객체입니다.

        Returns:
            None: 인스턴스 초기화만 수행하고 값을 반환하지 않습니다.
        """
        super().__init__(driver)
        self.locator = GmailHomePageLocator()

    def check_home_image_is_displayed(self) -> bool:
        """
        Gmail 홈 화면을 식별하는 이미지 또는 Gmail 링크가 표시되는지 확인합니다.

        Args:
            없음

        Returns:
            bool: Gmail 홈 화면 식별 요소가 visible 상태이면 True, 아니면 False입니다.
        """
        return self._is_visible(self.locator.HOME_IMAGE)

    def click_login_button(self):
        """
        쿠키 동의 버튼이 있으면 처리한 뒤 로그인 버튼을 클릭하고 새 로그인 팝업 페이지로 전환합니다.

        Args:
            없음

        Returns:
            None: 페이지 객체의 page/driver를 새 팝업 Page로 갱신하고 값을 반환하지 않습니다.
        """
        self._accept_cookie_if_present()
        with self.page.expect_popup() as popup_info:
            self._click(self.locator.LOGIN_BUTTON)
        self.page = popup_info.value
        self.driver = self.page
        self.page.wait_for_load_state("domcontentloaded")

    def go_to_google_login_home(self):
        """
        Google 로그인 홈으로 이동하기 위해 로그인 버튼 클릭 동작을 실행합니다.

        Args:
            없음

        Returns:
            None: 로그인 페이지 이동 동작만 수행하고 값을 반환하지 않습니다.
        """
        self.click_login_button()

    def _accept_cookie_if_present(self):
        """
        Gmail 홈 화면에 쿠키 동의 버튼이 표시되어 있으면 첫 번째 visible 버튼을 클릭합니다.

        Args:
            없음

        Returns:
            None: 쿠키 버튼이 있으면 클릭하고, 없으면 아무 값도 반환하지 않습니다.
        """
        buttons = self._find_elements(self.locator.COOKIE_ACCEPT_BUTTON)
        for button in buttons:
            if button.is_visible():
                button.click()
                break
