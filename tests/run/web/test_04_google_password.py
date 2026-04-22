import pytest

from src.web.pages.gmail_home_page import GmailHomePage
from src.web.pages.google_login_page import GoogleLoginPage
from src.web.pages.google_signup_page import GoogleSignUpPage
from tests.suite.suite_gmail_signup import SuiteGmailSignUp


PASSWORD_CASES = [
    ("no_input_password_and_password_again", "", "", "비밀번호를 입력", True),
    ("input_password_and_no_password_again", "sadasdsd123231", "", "비밀번호 확인", True),
    ("no_input_password_and_input_password_again", "", "sadasdsd123231", "비밀번호를 입력", True),
    ("input_password_and_input_different_password_again", "1q2w3e4r5t!", "1q2w3e4r5t!!", "비밀번호가 일치하지 않았습니다.", True),
    ("input_blank_password_and_input_blank_password_again", " ", " ", "비밀번호는 공백으로 시작하거나 끝날 수 없습니다.", True),
    ("input_first_blank_and_character_password_and_password_again", " 1q2w3e4r5t!!", " 1q2w3e4r5t!!", "비밀번호는 공백으로 시작하거나 끝날 수 없습니다.", True),
    ("input_one_character_password_and_password_again", "a", "a", "비밀번호는 8자 이상", True),
    ("input_just_eight_character_password_and_password_again", "homew12!", "homew12!", "비밀번호는 8자 이상", False),
    ("input_over_30_character_password_and_password_again", "homew12!homew12!homew12!homew12!homew12!homew12!", "homew12!homew12!homew12!homew12!homew12!homew12!", "비밀번호는 8자 이상", False),
    ("just_english_character_password_and_password_again", "qwerasdf", "qwerasdf", "문자, 숫자, 기호를 조합해 보세요", True),
    ("english_and_number_character_password_and_password_again", "1q2w3e4r5t", "1q2w3e4r5t", "문자, 숫자, 기호를 조합해 보세요", True),
    ("special_character_and_number_character_password_and_password_again", "123!@#$@!", "123!@#$@!", "문자, 숫자, 기호를 조합해 보세요", False),
    ("input_only_number_character_password_and_password_again", "91827842", "91827842", "문자, 숫자, 기호를 조합해 보세요", True),
    ("input_only_upper_english_character_password_and_password_again", "QWERASDF", "QWERASDF", "문자, 숫자, 기호를 조합해 보세요", False),
    ("input_blank_between_character", "1q2w 345", "1q2w 345", "문자, 숫자, 기호를 조합해 보세요", False),
]


def _open_password_step(page):
    google_home_page = GmailHomePage(page)
    google_login_page = GoogleLoginPage(page)
    google_signup_page = GoogleSignUpPage(page)
    base_testsuite = SuiteGmailSignUp(page, google_home_page, google_login_page, google_signup_page)

    base_testsuite.step_check_home_image_and_click_login_button()
    base_testsuite.step_check_login_page_and_click_create_account_button()
    base_testsuite.step_check_and_input_name()
    base_testsuite.step_check_and_input_birthday_and_gender()
    base_testsuite.step_check_and_create_mail_address()
    assert google_signup_page.check_title_text("안전한 비밀번호 만들기")
    assert google_signup_page.check_title_sub_text("문자, 숫자, 기호를 조합하여 안전한 비밀번호를 만드세요.")
    return google_signup_page


class Test04GooglePassword:
    """
    비밀번호 만들기 화면의 테스트케이스를 생성합니다.
    """

    @pytest.mark.parametrize(
        ("case_name", "password", "password_again", "message", "expected"),
        PASSWORD_CASES,
        ids=[case[0] for case in PASSWORD_CASES],
    )
    def test_password_validation(self, case_name, password, password_again, message, expected):
        google_signup_page = _open_password_step(self.page)
        google_signup_page.input_password(password)
        google_signup_page.input_password_again(password_again)
        google_signup_page.click_next_button()

        assert google_signup_page.check_password_error_message(message) is expected

    def test_click_check_visible_password_and_check_password_and_password_again(self):
        google_signup_page = _open_password_step(self.page)
        google_signup_page.input_password("1q2w3e4r5t")
        google_signup_page.input_password_again("1q2w3e4r5t")
        google_signup_page.click_view_password()

        assert google_signup_page.get_password() == "1q2w3e4r5t"
        assert google_signup_page.get_password_again_field() == "1q2w3e4r5t"

    def test_click_check_visible_password_and_input_wrong_pattern_password_1(self):
        google_signup_page = _open_password_step(self.page)
        google_signup_page.input_password("qwerasdf")
        google_signup_page.input_password_again("qwerasdf")
        google_signup_page.click_view_password()
        google_signup_page.click_next_button()

        assert google_signup_page.get_password() != ""
        assert google_signup_page.get_password() == "qwerasdf"
        assert google_signup_page.get_password_again_field() != ""
        assert google_signup_page.check_password_error_message("문자, 숫자, 기호를 조합해 보세요")

    def test_click_check_visible_password_and_input_wrong_pattern_password_2(self):
        google_signup_page = _open_password_step(self.page)
        google_signup_page.input_password("aa")
        google_signup_page.input_password_again("aa")
        google_signup_page.click_view_password()
        google_signup_page.click_next_button()

        assert google_signup_page.get_password() == "aa"
        assert google_signup_page.get_password_again_field() == "aa"
        assert google_signup_page.check_password_error_message("비밀번호는 8자 이상")

    def test_click_check_visible_password_and_input_wrong_pattern_password_3(self):
        google_signup_page = _open_password_step(self.page)
        google_signup_page.input_password("1q2w3e4r5t!!")
        google_signup_page.input_password_again("1q2w3e4r5t!")
        google_signup_page.click_view_password()
        google_signup_page.click_next_button()

        assert google_signup_page.get_password() == "1q2w3e4r5t!!"
        assert google_signup_page.get_password_again_field() != "1q2w3e4r5t!"
        assert google_signup_page.get_password_again_field() == ""
        assert google_signup_page.check_password_error_message("비밀번호가 일치하지 않았습니다.")
