import pytest

from tests.suite.suite_gmail_signup import SuiteGmailSignUp
from src.web.pages.gmail_home_page import GmailHomePage
from src.web.pages.google_login_page import GoogleLoginPage
from src.web.pages.google_signup_page import GoogleSignUpPage


class Test03GoogleMailAddress:
    """
    이메일 만들기 화면의 테스트를 수행합니다.
    """

    def _open_mail_address_page(self):
        """
        Gmail 홈에서 Google 회원가입 Gmail 주소 입력 화면까지 이동합니다.

        Args:
            없음

        Returns:
            GoogleSignUpPage: Gmail 주소 입력 화면까지 이동한 뒤 사용할 Google 회원가입 페이지 객체입니다.
        """
        google_home_page = GmailHomePage(self.page)
        google_login_page = GoogleLoginPage(self.page)
        google_signup_page = GoogleSignUpPage(self.page)
        base_testsuite = SuiteGmailSignUp(self.page, google_home_page, google_login_page, google_signup_page)

        base_testsuite.step_check_home_image_and_click_login_button()
        base_testsuite.step_check_login_page_and_click_create_account_button()
        base_testsuite.step_check_and_input_name()
        base_testsuite.step_check_and_input_birthday_and_gender()
        return google_signup_page

    @pytest.mark.parametrize(
        "mail_address, expected_text, expected_result",
        [
            ("", "Gmail 주소를 입력하세요.", True),
            (" ", "필수 입력란은 반드시 입력해야 합니다", True),
            ("!@#", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", True),
            ("유다훈테스트", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", True),
            ("19911107", "하나의 알파벳 문자", True),
            ("04024", "사용자 이름은 6자에서 30자", True),
            ("04024a", "사용자 이름은 6자에서 30자", False),
            ("04024a04024asdsd232145121asdzx", "사용자 이름은 6자에서 30자", False),
            ("04024a04024asdsd232145121asdzxsds", "사용자 이름은 6자에서 30자", True),
            ("dahun4032", "이미 사용 중인 사용자 이름입니다.", True),
            ("dahun4032!^%#$", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", True),
            ("portfolio.mail_ydh@naver.com", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", True),
            ("PORTFOLIOMAIL_ydh", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", True),
            ("PORTworkFOLIO_ydh", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", True),
            ("PORTFOLIOMAIL12", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", False),
            ("PORTFOLIO.MAIL12", "글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.", False),
        ],
    )
    def test_mail_address_validation(self, mail_address, expected_text, expected_result):
        """
        Gmail 주소 입력값에 따른 에러 메시지 표시 여부를 검증합니다.

        Args:
            mail_address (str): Gmail 주소 입력 필드에 입력할 테스트 문자열입니다.
            expected_text (str): Gmail 주소 에러 영역에서 기대하는 부분 문자열입니다.
            expected_result (bool): 기대 메시지가 표시되어야 하면 True, 표시되지 않아야 하면 False입니다.

        Returns:
            None: assertion으로 검증하며 값을 반환하지 않습니다.
        """
        google_signup_page = self._open_mail_address_page()

        google_signup_page.create_my_gmail_address(mail_address)
        google_signup_page.click_next_button()

        assert google_signup_page.check_mail_address_error_message(expected_text) is expected_result
