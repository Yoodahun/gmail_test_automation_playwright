import pytest

from tests.suite.suite_gmail_signup import SuiteGmailSignUp
from src.web.pages.gmail_home_page import GmailHomePage
from src.web.pages.google_login_page import GoogleLoginPage
from src.web.pages.google_signup_page import GoogleSignUpPage


class Test01GoogleCreateAccount:
    """
    계정만들기 페이지의 테스트를 수행합니다.
    """

    def _open_signup_page(self):
        """
        Gmail 홈에서 Google 회원가입 이름 입력 화면까지 이동합니다.

        Args:
            없음

        Returns:
            GoogleSignUpPage: 이름 입력 화면까지 이동한 뒤 사용할 Google 회원가입 페이지 객체입니다.
        """
        google_home_page = GmailHomePage(self.page)
        google_login_page = GoogleLoginPage(self.page)
        google_signup_page = GoogleSignUpPage(self.page)
        base_testsuite = SuiteGmailSignUp(self.page, google_home_page, google_login_page, google_signup_page)

        base_testsuite.step_check_home_image_and_click_login_button()
        base_testsuite.step_check_login_page_and_click_create_account_button()
        return google_signup_page

    @pytest.mark.parametrize(
        "firstname, lastname, expected_text, expected_result",
        [
            ("", "", "이름을 입력하세요.", True),
            (" ", "", "이름을 입력하세요.", True),
            ("유 다훈", "다 훈", "이름을 정확하게", False),
            ("!@#$", "", "이름을 정확하게", True),
            ("1234", "", "이름을 정확하게", False),
            ("유14", "", "이름을 정확하게", False),
            ("유14다훈", "", "이름을 정확하게", False),
            ("유다훈", "!@#$", "이름을 정확하게", True),
            ("1234", "!@#$", "이름을 정확하게", True),
        ],
    )
    def test_create_account_name_validation(self, firstname, lastname, expected_text, expected_result):
        """
        이름/성 입력값에 따라 Google 회원가입 이름 단계의 에러 메시지 표시 여부를 검증합니다.

        Args:
            firstname (str): 이름 입력 필드에 입력할 테스트 문자열입니다.
            lastname (str): 성 입력 필드에 입력할 테스트 문자열입니다.
            expected_text (str): 이름 에러 메시지 영역에서 기대하는 부분 문자열입니다.
            expected_result (bool): 기대 메시지가 표시되어야 하면 True, 표시되지 않아야 하면 False입니다.

        Returns:
            None: assertion으로 검증하며 값을 반환하지 않습니다.
        """
        google_signup_page = self._open_signup_page()

        google_signup_page.input_firstname(firstname)
        google_signup_page.input_lastname(lastname)
        google_signup_page.click_next_button()

        assert google_signup_page.check_name_error_message(expected_text) is expected_result
