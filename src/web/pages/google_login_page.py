from playwright.sync_api import Page

from src.base_page import BasePage
from src.web.locators.google_login_page_locator import GoogleLoginPageLocator


class GoogleLoginPage(BasePage):
    """
    구글 로그인 페이지입니다.
    """

    def __init__(self, driver: Page, platform: str = "web"):
        """
        Google 로그인 페이지 객체를 생성하고 플랫폼 값과 locator를 초기화합니다.

        Args:
            driver (Page): Google 로그인 화면을 조작할 Playwright Page 객체입니다.
            platform (str): 테스트 대상 플랫폼 이름이며 기본값은 web입니다.

        Returns:
            None: 인스턴스 초기화만 수행하고 값을 반환하지 않습니다.
        """
        super().__init__(driver)
        self.platform = platform
        self.locator = GoogleLoginPageLocator()

    def check_login_page_elements(self) -> bool:
        """
        로그인 페이지의 헤더와 계정 만들기 버튼이 표시되는지 확인합니다.

        Args:
            없음

        Returns:
            bool: 헤더 텍스트가 로그인이고 계정 만들기 버튼이 visible 상태이면 True, 아니면 False입니다.
        """
        self.logger.info(self.platform)
        header_text = self._get_text(self.locator.LOGIN_PAGE_HEADER_TEXT)
        self.logger.info(header_text)
        return header_text == "로그인" and self._is_visible(self.locator.CREATE_ACCOUNT_BUTTON)

    def click_create_personal_account_button(self):
        """
        계정 만들기 메뉴를 열고 개인용 계정 만들기 옵션을 클릭합니다.

        Args:
            없음

        Returns:
            None: 메뉴 클릭 동작만 수행하고 값을 반환하지 않습니다.
        """
        self._click(self.locator.CREATE_ACCOUNT_BUTTON)
        self._click(self.locator.CREATE_ACCOUNT_OPTION_PERSONAL)
