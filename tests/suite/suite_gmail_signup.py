import time

from playwright.sync_api import Page

from src.web.pages.gmail_home_page import GmailHomePage as WebGmailHomePage
from src.web.pages.google_login_page import GoogleLoginPage
from src.web.pages.google_signup_page import GoogleSignUpPage


class SuiteGmailSignUp:
    """
    구글 회원가입하는 테스트의 test suite입니다.
    """

    def __init__(
        self,
        driver: Page,
        home_page: WebGmailHomePage,
        google_login_page: GoogleLoginPage,
        google_signup_page: GoogleSignUpPage,
    ):
        """
        Gmail 회원가입 공통 시나리오 suite를 생성합니다.

        Args:
            driver (Page): 현재 테스트에서 사용하는 Playwright Page 객체입니다.
            home_page (WebGmailHomePage): Gmail 홈 화면 동작을 담당하는 페이지 객체입니다.
            google_login_page (GoogleLoginPage): Google 로그인 화면 동작을 담당하는 페이지 객체입니다.
            google_signup_page (GoogleSignUpPage): Google 회원가입 화면 동작을 담당하는 페이지 객체입니다.

        Returns:
            None: suite 상태 초기화만 수행하고 값을 반환하지 않습니다.
        """
        self.driver = driver
        self.__home_page = home_page
        self.__google_login_page = google_login_page
        self.__google_signup_page = google_signup_page

    def step_check_home_image_and_click_login_button(self):
        """
        Gmail 홈 화면 식별 요소를 확인한 뒤 로그인 버튼을 클릭해 로그인 팝업 Page로 전환합니다.

        Args:
            없음

        Returns:
            None: 내부 페이지 객체들의 page/driver 참조를 새 팝업 Page로 갱신하고 값을 반환하지 않습니다.
        """
        assert self.__home_page.check_home_image_is_displayed()
        self.__home_page.click_login_button()
        self.driver = self.__home_page.page
        self.__google_login_page.page = self.driver
        self.__google_login_page.driver = self.driver
        self.__google_signup_page.page = self.driver
        self.__google_signup_page.driver = self.driver

    def step_check_gmail_home_and_go_login_page_on_mobile_app(self):
        """
        Gmail 홈에서 Google 로그인 홈으로 이동합니다.

        Args:
            없음

        Returns:
            None: 로그인 페이지 이동 동작만 수행하고 값을 반환하지 않습니다.
        """
        self.__home_page.go_to_google_login_home()

    def step_check_login_page_and_click_create_account_button(self):
        """
        Google 로그인 화면의 필수 요소를 확인한 뒤 개인용 계정 만들기 메뉴를 클릭합니다.

        Args:
            없음

        Returns:
            None: 로그인 화면 검증과 메뉴 클릭 동작만 수행하고 값을 반환하지 않습니다.
        """
        assert self.__google_login_page.check_login_page_elements()
        self.__google_login_page.click_create_personal_account_button()

    def step_check_and_input_name(self):
        """
        이름 입력 화면의 제목/부제목을 확인하고 기본 테스트 이름 값을 입력합니다.

        Args:
            없음

        Returns:
            None: 이름 입력 후 다음 단계로 이동하고 값을 반환하지 않습니다.
        """
        assert self.__google_signup_page.check_title_text("Google 계정 만들기")
        assert self.__google_signup_page.check_title_sub_text("이름을 입력하세요.")
        self.__google_signup_page.input_lastname("유다훈")
        self.__google_signup_page.input_firstname("테스트")
        self.__google_signup_page.click_next_button()

    def step_check_and_input_birthday_and_gender(self):
        """
        기본 정보 화면의 제목/부제목을 확인하고 정상 생년월일과 성별 값을 입력합니다.

        Args:
            없음

        Returns:
            None: 생년월일/성별 입력 후 다음 단계로 이동하고 값을 반환하지 않습니다.
        """
        assert self.__google_signup_page.check_title_text("기본 정보")
        assert self.__google_signup_page.check_title_sub_text("생일과 성별을 입력하세요.")
        self.__google_signup_page.input_year("2002")
        self.__google_signup_page.input_month("11")
        self.__google_signup_page.input_day("5")
        self.__google_signup_page.input_gender("남자")
        self.__google_signup_page.click_next_button()

    def step_check_and_create_mail_address(self):
        """
        Gmail 주소 선택 화면의 제목/부제목을 확인하고 기본 Gmail 주소를 입력합니다.

        Args:
            없음

        Returns:
            None: Gmail 주소 입력 후 다음 단계로 이동하고 값을 반환하지 않습니다.
        """
        assert self.__google_signup_page.check_title_text("Gmail 주소 선택하기")
        assert self.__google_signup_page.check_title_sub_text("Gmail 주소를 선택하거나 새 Gmail 주소를 만드세요.")
        self.__google_signup_page.create_my_gmail_address("portfolio.mail.ydh")
        self.__google_signup_page.click_next_button()

    def step_check_and_create_password(self):
        """
        비밀번호 생성 화면의 제목/부제목을 확인하고 정상 비밀번호를 입력합니다.

        Args:
            없음

        Returns:
            None: 비밀번호 입력 후 다음 단계로 이동하고 값을 반환하지 않습니다.
        """
        password: str = "1q2w3e4r5t!@"
        assert self.__google_signup_page.check_title_text("안전한 비밀번호 만들기")
        assert self.__google_signup_page.check_title_sub_text("문자, 숫자, 기호를 조합하여 안전한 비밀번호를 만드세요.")
        self.__google_signup_page.input_pasword_and_password_again(password)

        time.sleep(2)
        self.__google_signup_page.click_next_button()
        time.sleep(5)

    def step_check_phone_number_verification_title(self):
        """
        전화번호 또는 보안문자 확인 단계의 제목을 검증합니다.

        Args:
            없음

        Returns:
            None: 제목 검증 후 대기만 수행하고 값을 반환하지 않습니다.
        """
        assert self.__google_signup_page.check_title_text("보안문자 입력")
        time.sleep(2)

    def step_check_input_more_information_page_title(self):
        """
        계정 생성 전 추가 정보 확인 화면의 제목을 검증합니다.

        Args:
            없음

        Returns:
            None: 제목 검증 후 대기만 수행하고 값을 반환하지 않습니다.
        """
        assert self.__google_signup_page.check_title_text("계정을 만들기 전에 일부 정보를 확인하세요")
        time.sleep(2)
