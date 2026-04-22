import pytest

from src.web.pages.gmail_home_page import GmailHomePage
from src.web.pages.google_login_page import GoogleLoginPage
from src.web.pages.google_signup_page import GoogleSignUpPage
from tests.suite.suite_gmail_signup import SuiteGmailSignUp


BIRTHDAY_AND_GENDER_CASES = [
    ("no_input_birthday_and_input_gender", "", "", "", "남자", "", "", "정확히 입력해 주세요.", True, None, False, None, False, None),
    ("no_input_year_and_other_input", "", None, None, "남자", "", "", "정확히 입력해 주세요.", True, None, False, None, False, None),
    ("no_input_month_and_other_input", None, "", None, "남자", "", "", "정확히 입력해 주세요.", True, None, False, None, False, None),
    ("no_input_date_and_other_input", None, None, "", "남자", "", "", "정확히 입력해 주세요.", True, None, False, None, False, None),
    ("input_minus_year_and_other_input", "-120", None, None, "남자", "", "", "유효한 날짜", True, "호칭을 선택", False, None, False, None),
    ("input_past_old_year_and_other_input", "1800", None, None, "남자", "", "", "유효한 날짜", True, "호칭을 선택", False, None, False, None),
    ("input_three_character_year_and_other_input", "199", None, None, "남자", "", "", "유효한 날짜", True, "호칭을 선택", False, None, False, None),
    ("input_three_character_day_and_other_input", None, None, "121", "남자", "", "", "유효한 날짜", False, "호칭을 선택", False, None, False, "이메일 주소 만들기"),
    ("input_leap_day_on_leap_year_and_other_input", "2020", "2", "29", "남자", "", "", "유효한 날짜", False, "호칭을 선택", False, None, False, "이메일 주소 만들기"),
    ("input_leap_day_on_not_leap_year_and_other_input", "2019", "2", "29", "남자", "", "", "유효한 날짜", True, "호칭을 선택", False, None, False, None),
    ("input_minus_day_and_other_input", None, None, "-9", "남자", "", "", "유효한 날짜", True, "호칭을 선택", False, None, False, None),
    ("no_input_gender_and_other_input", None, None, None, "", "", "", "정확히 입력해 주세요.", False, "성별을 선택", True, None, False, None),
    ("gender_woman_and_other_input", None, None, None, "여자", "", "", None, False, None, False, None, False, "이메일 주소 만들기"),
    ("not_open_and_other_input", None, None, None, "공개 안함", "", "", None, False, None, False, None, False, "이메일 주소 만들기"),
    ("custom_gender_no_input_and_other_input", None, None, None, "맞춤", "", "", "유효한 날짜", False, "호칭을 선택", True, "자신을 가장 잘 나타내는 성별을 알려주세요", True, None),
    ("custom_gender_character_and_no_input_genderpronoun_and_other_input", None, None, None, "맞춤", "가나다", "", "유효한 날짜", False, "호칭을 선택", True, "자신을 가장 잘 나타내는 성별을 알려주세요", False, None),
    ("pairwise_2", None, None, "", "공개 안함", "", "", "정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("pairwise_3", "", "", "", "맞춤", "가나다", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", True, "자신을 가장 잘 나타내는 성별을 알려주세요", False, None),
    ("pairwise_4", "", "", "", "공개 안함", "", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("pairwise_6", None, "", None, "공개 안함", "", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("pairwise_8", None, None, None, "남자", "", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("pairwise_9", None, "", None, "맞춤", "", "여자", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, "자신을 가장 잘 나타내는 성별을 알려주세요", True, None),
    ("pairwise_10", None, None, "", "여자", "", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("pairwise_11", None, None, "", "맞춤", "가나다", "남자", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, "자신을 가장 잘 나타내는 성별을 알려주세요", False, None),
    ("pairwise_12", "", None, None, "맞춤", "가나다", "기타", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, "자신을 가장 잘 나타내는 성별을 알려주세요", False, None),
    ("pairwise_13", "", "", "", "남자", "", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("pairwise_14", "", "", "", "여자", "", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("pairwise_15", None, "", None, "여자", "", "", "생년월일을 정확히 입력해 주세요.", True, "호칭을 선택", False, None, False, None),
    ("no_input_birthday_and_gender", "", "", "", "", "", "", "정확히 입력해 주세요.", True, "성별을 선택", True, None, False, None),
    ("no_input_birthday_and_custom_gender", "", "", "", "맞춤", "", "", "정확히 입력해 주세요.", True, "호칭을 선택", True, "자신을 가장 잘 나타내는 성별을 알려주세요", True, None),
    ("custom_gender_character_and_no_input_genderpronoun_and_birthday", None, None, None, "맞춤", "가나다", "", "생년월일을 정확히 입력", True, "호칭을 선택", True, "자신을 가장 잘 나타내는 성별을 알려주세요", False, None),
    ("custom_gender_pronoun_and_other_no_input", None, None, None, "맞춤", "", "기타", "생년월일을 정확히 입력", True, "호칭을 선택", False, "자신을 가장 잘 나타내는 성별을 알려주세요", True, None),
]


def _open_birthday_and_gender_step(page):
    google_home_page = GmailHomePage(page)
    google_login_page = GoogleLoginPage(page)
    google_signup_page = GoogleSignUpPage(page)
    base_testsuite = SuiteGmailSignUp(page, google_home_page, google_login_page, google_signup_page)

    base_testsuite.step_check_home_image_and_click_login_button()
    base_testsuite.step_check_login_page_and_click_create_account_button()
    base_testsuite.step_check_and_input_name()
    return google_signup_page


def _input_birth_fields(google_signup_page, year, month, day):
    if year is None:
        google_signup_page.input_year()
    else:
        google_signup_page.input_year(year)

    if month is None:
        google_signup_page.input_month()
    else:
        google_signup_page.input_month(month)

    if day is None:
        google_signup_page.input_day()
    else:
        google_signup_page.input_day(day)


class Test02GoogleBirthdayAndGender:
    """
    기본정보 입력페이지에서 날짜와 성별에 대한 테스트케이스를 묶어놓았습니다.
    """

    @pytest.mark.parametrize(
        (
            "case_name",
            "year",
            "month",
            "day",
            "gender",
            "custom_gender",
            "gender_pronoun",
            "date_message",
            "date_expected",
            "gender_message",
            "gender_expected",
            "custom_gender_message",
            "custom_gender_expected",
            "next_title",
        ),
        BIRTHDAY_AND_GENDER_CASES,
        ids=[case[0] for case in BIRTHDAY_AND_GENDER_CASES],
    )
    def test_birthday_and_gender_validation(
        self,
        case_name,
        year,
        month,
        day,
        gender,
        custom_gender,
        gender_pronoun,
        date_message,
        date_expected,
        gender_message,
        gender_expected,
        custom_gender_message,
        custom_gender_expected,
        next_title,
    ):
        google_signup_page = _open_birthday_and_gender_step(self.page)

        google_signup_page.check_title_text("기본 정보")
        google_signup_page.check_title_sub_text("생일과 성별을 입력하세요.")
        _input_birth_fields(google_signup_page, year, month, day)
        google_signup_page.input_gender(gender, custom_gender=custom_gender, gender_pronoun=gender_pronoun)
        google_signup_page.click_next_button()

        if date_message is not None:
            assert google_signup_page.check_date_error_message(date_message) is date_expected
        if gender_message is not None:
            assert google_signup_page.check_gender_error_message(gender_message) is gender_expected
        if custom_gender_message is not None:
            assert google_signup_page.check_custom_gender_input_error_message(custom_gender_message) is custom_gender_expected
        if next_title is not None:
            assert google_signup_page.check_title_text(next_title)
