from src.web.pages.gmail_home_page import GmailHomePage
from src.web.pages.google_login_page import GoogleLoginPage
from src.web.pages.google_signup_page import GoogleSignUpPage
from tests.suite.suite_gmail_signup import SuiteGmailSignUp


class TestGoogleSignUpHappyCase:
    """
    Gmail 회원가입 기본 정상 플로우를 검증하는 테스트 클래스입니다.
    """

    def test_google_sign_up_happycase(self):
        """
        Gmail 회원가입 기본 정상 플로우가 추가 정보 확인 화면까지 이어지는지 검증합니다.

        Args:
            없음

        Returns:
            None: suite step 내부 assertion으로 검증하며 값을 반환하지 않습니다.
        """
        google_home_page = GmailHomePage(self.page)
        google_login_page = GoogleLoginPage(self.page)
        google_signup_page = GoogleSignUpPage(self.page)
        base_testsuite = SuiteGmailSignUp(self.page, google_home_page, google_login_page, google_signup_page)

        base_testsuite.step_check_home_image_and_click_login_button()
        base_testsuite.step_check_login_page_and_click_create_account_button()
        base_testsuite.step_check_and_input_name()
        base_testsuite.step_check_and_input_birthday_and_gender()
        base_testsuite.step_check_and_create_mail_address()
        base_testsuite.step_check_and_create_password()
        base_testsuite.step_check_input_more_information_page_title()
