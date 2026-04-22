import time

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect

from src.base_page import BasePage
from src.web.locators.google_signup_page_locator import GoogleSignUpPageLocator


class GoogleSignUpPage(BasePage):
    """
    구글 회원가입 페이지입니다.
    """

    def __init__(self, driver: Page, platform: str = "web"):
        """
        Google 회원가입 페이지 객체를 생성하고 상태값과 locator를 초기화합니다.

        Args:
            driver (Page): Google 회원가입 화면을 조작할 Playwright Page 객체입니다.
            platform (str): 테스트 대상 플랫폼 이름이며 기본값은 web입니다.

        Returns:
            None: 인스턴스 초기화만 수행하고 값을 반환하지 않습니다.
        """
        super().__init__(driver)
        self.custom_gender_flag = False
        self.platform = platform
        self.locator = GoogleSignUpPageLocator()

    def check_title_text(self, header_text: str) -> bool:
        """
        현재 회원가입 화면의 메인 헤더가 기대 문구 또는 허용 alias 문구와 일치하는지 확인합니다.

        Args:
            header_text (str): 화면에서 기대하는 메인 헤더 텍스트입니다.

        Returns:
            bool: 현재 헤더가 기대 문구 집합에 포함되거나 대기 후 일치하면 True, 아니면 False입니다.
        """
        time.sleep(0.3)

        if self.platform != "web" and header_text == "보안문자 입력":
            header_text = "전화번호를 추가하시겠습니까?"

        title_locator = ("xpath", '//*[@id="headingText"]/span')
        try:
            text = self._get_text(title_locator)
            self.logger.info("화면별 헤더 텍스트 : %s", text)
            if text in self.__expected_texts(header_text):
                return True
            return self.__wait_until_title_text_matches(title_locator, header_text)
        except PlaywrightTimeoutError:
            return False

    def check_title_sub_text(self, sub_text: str) -> bool:
        """
        현재 회원가입 화면의 서브 헤더가 기대 문구 또는 허용 alias 문구와 일치하는지 확인합니다.

        Args:
            sub_text (str): 화면에서 기대하는 서브 헤더 텍스트입니다.

        Returns:
            bool: 현재 서브 헤더가 기대 문구 집합에 포함되면 True, 아니면 False입니다.
        """
        time.sleep(0.3)
        try:
            text = self._get_text(("xpath", '//*[@id="headingSubtext"]/span'))
            self.logger.info("화면별 서브헤더 텍스트 : %s", text)
            return text in self.__expected_texts(sub_text)
        except PlaywrightTimeoutError:
            return False

    def get_error_message(self) -> str:
        """
        화면 상단 또는 aria-live 영역에 표시되는 경고 메시지를 조회합니다.

        Args:
            없음

        Returns:
            str: 경고 메시지 요소의 텍스트입니다.
        """
        return self._get_text(self.locator.WARNING_MESSAGE)

    def click_next_button(self):
        """
        회원가입 화면의 다음 버튼을 클릭합니다.

        Args:
            없음

        Returns:
            None: 다음 버튼 클릭 동작만 수행하고 값을 반환하지 않습니다.
        """
        time.sleep(0.3)
        self._click(self.locator.BUTTON_NEXT)

    def input_lastname(self, lastname: str):
        """
        성 입력 필드에 값을 입력합니다.

        Args:
            lastname (str): 성 입력 필드에 채울 문자열입니다.

        Returns:
            None: 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        self._input(self.locator.INPUT_LAST_NAME_FIELD, lastname)

    def input_firstname(self, firstname: str):
        """
        이름 입력 필드에 값을 입력합니다.

        Args:
            firstname (str): 이름 입력 필드에 채울 문자열입니다.

        Returns:
            None: 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        self._input(self.locator.INPUT_FIRST_NAME_FIELD, firstname)

    def input_year(self, year: str = "2002"):
        """
        생년월일 단계의 연도 필드에 값을 입력합니다.

        Args:
            year (str): 연도 입력 필드에 채울 문자열이며 기본값은 2002입니다.

        Returns:
            None: 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        time.sleep(0.3)
        self._input(self.locator.INPUT_YEAR_FIELD, year)

    def input_month(self, month: str = "11"):
        """
        생년월일 단계의 월 드롭다운에서 값을 선택합니다.

        Args:
            month (str): 월 드롭다운에서 선택할 data-value 문자열이며 기본값은 11입니다.

        Returns:
            None: month 값이 있으면 드롭다운 선택을 수행하고 값을 반환하지 않습니다.
        """
        time.sleep(0.3)
        if month:
            self.__select_dropdown_option(self.locator.SELECT_MONTH_FIELD, value=month)

    def input_day(self, day: str = "7"):
        """
        생년월일 단계의 일 필드에 값을 입력합니다.

        Args:
            day (str): 일 입력 필드에 채울 문자열이며 기본값은 7입니다.

        Returns:
            None: 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        time.sleep(0.3)
        self._input(self.locator.INPUT_DAY_FIELD, day)

    def input_gender(self, gender: str, custom_gender: str = "", gender_pronoun: str = ""):
        """
        성별 드롭다운을 선택하고, 맞춤 성별일 때 추가 입력과 호칭 선택을 처리합니다.

        Args:
            gender (str): 성별 드롭다운에서 선택할 표시 텍스트입니다.
            custom_gender (str): gender가 맞춤일 때 맞춤 성별 입력 필드에 채울 문자열입니다.
            gender_pronoun (str): gender가 맞춤일 때 선택할 호칭 드롭다운 표시 텍스트입니다.

        Returns:
            None: 성별 관련 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        time.sleep(0.3)

        if not gender:
            return

        self.__select_dropdown_option(self.locator.SELECT_GENDER_FIELD, text=gender)

        if gender == "맞춤":
            self.custom_gender_flag = True
            self._find_element_for_wait(self.locator.INPUT_CUSTOM_GENDER_FIELD).locator("input").fill(custom_gender)
            if gender_pronoun != "":
                self.__select_dropdown_option(("id", "genderpronoun"), text=gender_pronoun)

    def create_my_gmail_address(self, mail_address: str):
        """
        내 Gmail 주소 만들기 옵션을 선택하고 Gmail 주소 입력 필드에 값을 입력합니다.

        Args:
            mail_address (str): Gmail 사용자 이름 입력 필드에 채울 문자열입니다.

        Returns:
            None: 옵션 선택과 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        time.sleep(0.3)
        self.page.get_by_text("내 Gmail 주소 만들기", exact=True).click()
        self._input(self.locator.INPUT_GMAIL_ADDRESS_FIELD, mail_address)

    def input_pasword_and_password_again(self, password):
        """
        비밀번호와 비밀번호 확인 필드에 같은 값을 입력합니다.

        Args:
            password (str): 두 비밀번호 필드에 공통으로 입력할 문자열입니다.

        Returns:
            None: 비밀번호 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        self.input_password(password)
        self.input_password_again(password)

    def input_password(self, password: str):
        """
        비밀번호 입력 필드에 값을 입력합니다.

        Args:
            password (str): 비밀번호 필드에 채울 문자열입니다.

        Returns:
            None: 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        self._input(self.locator.INPUT_PASSWORD_FILED, password)

    def input_password_again(self, password: str):
        """
        비밀번호 확인 입력 필드에 값을 입력합니다.

        Args:
            password (str): 비밀번호 확인 필드에 채울 문자열입니다.

        Returns:
            None: 입력 동작만 수행하고 값을 반환하지 않습니다.
        """
        self._input(self.locator.INPUT_PASSWORD_CONFIRM_FILED, password)

    def click_view_password(self):
        """
        비밀번호 보기 체크박스를 클릭합니다.

        Args:
            없음

        Returns:
            None: 체크박스 클릭 동작만 수행하고 값을 반환하지 않습니다.
        """
        time.sleep(0.3)
        self._click(self.locator.CHECKBOX_VIEW_PASWORD)

    def get_password(self) -> str:
        """
        비밀번호 입력 필드의 현재 값을 조회합니다.

        Args:
            없음

        Returns:
            str: 비밀번호 입력 필드의 현재 input value입니다.
        """
        time.sleep(0.5)
        return self._find_element_for_wait(self.locator.INPUT_PASSWORD_FILED).input_value()

    def get_password_again_field(self) -> str:
        """
        비밀번호 확인 입력 필드의 현재 값을 조회합니다.

        Args:
            없음

        Returns:
            str: 비밀번호 확인 입력 필드의 현재 input value입니다.
        """
        return self._find_element_for_wait(self.locator.INPUT_PASSWORD_CONFIRM_FILED).input_value()

    def check_name_error_message(self, text: str) -> bool:
        """
        이름 입력 단계의 에러 메시지에 기대 문구가 포함되는지 확인합니다.

        Args:
            text (str): 이름 에러 영역에서 기대하는 부분 문자열입니다.

        Returns:
            bool: 에러 메시지가 표시되고 기대 문구를 포함하면 True, 아니면 False입니다.
        """
        return self.__check_error_message(text, "name")

    def check_date_error_message(self, text: str) -> bool:
        """
        생년월일 입력 단계의 에러 메시지에 기대 문구가 포함되는지 확인합니다.

        Args:
            text (str): 생년월일 에러 영역에서 기대하는 부분 문자열입니다.

        Returns:
            bool: 에러 메시지가 표시되고 기대 문구를 포함하면 True, 아니면 False입니다.
        """
        return self.__check_error_message(text, "date")

    def check_gender_error_message(self, text: str) -> bool:
        """
        성별 또는 맞춤 성별 호칭 에러 메시지에 기대 문구가 포함되는지 확인합니다.

        Args:
            text (str): 성별 관련 에러 영역에서 기대하는 부분 문자열입니다.

        Returns:
            bool: 관련 에러 메시지가 표시되고 기대 문구를 포함하면 True, 아니면 False입니다.
        """
        if self.custom_gender_flag:
            return self.__check_error_message(text, "genderpronoun")
        return self.__check_error_message(text, "gender")

    def check_custom_gender_input_error_message(self, text: str) -> bool:
        """
        맞춤 성별 입력 필드의 에러 메시지에 기대 문구가 포함되는지 확인합니다.

        Args:
            text (str): 맞춤 성별 입력 에러 영역에서 기대하는 부분 문자열입니다.

        Returns:
            bool: 에러 영역이나 body 텍스트에 기대 문구가 포함되면 True, 아니면 False입니다.
        """
        try:
            error_message = self._find_element_for_wait(self.locator.CUSTOM_GENDER_ERROR_MESSAGE).inner_text()
            self.logger.info(error_message)
            return text in error_message
        except PlaywrightTimeoutError:
            return text in self._find_element(("tag name", "body")).inner_text()

    def check_mail_address_error_message(self, text: str) -> bool:
        """
        Gmail 주소 입력 단계의 에러 메시지에 기대 문구가 포함되는지 확인합니다.

        Args:
            text (str): Gmail 주소 에러 영역에서 기대하는 부분 문자열입니다.

        Returns:
            bool: 주소 에러 메시지가 표시되고 기대 문구를 포함하면 True, 아니면 False입니다.
        """
        try:
            error_message = self._get_text(self.locator.ADDRESS_ERROR_MESSAGE)
            self.logger.info(error_message)
            return text in error_message
        except PlaywrightTimeoutError:
            return False

    def check_password_error_message(self, text: str) -> bool:
        """
        비밀번호 입력 단계의 에러 메시지에 기대 문구가 포함되는지 확인합니다.

        Args:
            text (str): 비밀번호 에러 영역에서 기대하는 부분 문자열입니다.

        Returns:
            bool: 비밀번호 에러 메시지가 표시되고 기대 문구를 포함하면 True, 아니면 False입니다.
        """
        try:
            time.sleep(0.5)
            password_error = self._get_text(self.locator.PASSWORD_ERROR_MESSAGE)
            self.logger.info(password_error)
            return text in password_error
        except PlaywrightTimeoutError:
            return False

    def __check_error_message(self, text: str, locator_sub_text: str) -> bool:
        """
        공통 에러 영역 id 규칙을 사용해 에러 메시지 포함 여부를 확인합니다.

        Args:
            text (str): 에러 메시지에서 기대하는 부분 문자열입니다.
            locator_sub_text (str): 에러 영역 id를 만들 때 사용할 접두어입니다.

        Returns:
            bool: 에러 요소 또는 body 텍스트에 기대 문구가 포함되면 True, 아니면 False입니다.
        """
        locator_text = f"//*[@id='{locator_sub_text}Error']"
        if locator_sub_text == "name":
            locator = ("xpath", f"{locator_text}//span")
        elif locator_sub_text == "date":
            locator = ("xpath", f"{locator_text}/div")
        else:
            locator = ("xpath", locator_text)

        self.logger.info(locator)
        try:
            element = self._find_element_for_wait(locator)
            return element.is_visible() and text in element.inner_text()
        except PlaywrightTimeoutError:
            return text in self._find_element(("tag name", "body")).inner_text()

    def __select_dropdown_option(self, dropdown_locator, text: str = "", value: str = ""):
        """
        Google 회원가입 화면의 커스텀 드롭다운을 열고 표시 텍스트 또는 data-value로 옵션을 선택합니다.

        Args:
            dropdown_locator (LocatorSpec): 클릭할 드롭다운 컨테이너의 locator입니다.
            text (str): 선택할 옵션의 표시 텍스트입니다.
            value (str): 선택할 옵션의 data-value 값입니다.

        Returns:
            None: 옵션 선택 동작만 수행하고 값을 반환하지 않습니다.
        """
        dropdown = self._find_element_for_wait(dropdown_locator)
        dropdown.locator("[role='combobox']").click()
        dropdown_id = dropdown.get_attribute("id")

        if dropdown_id:
            if value:
                option_locator = (
                    "xpath",
                    f"//*[@id='{dropdown_id}']//li[@role='option' and @data-value='{value}' and normalize-space()]",
                )
            else:
                option_locator = ("xpath", f"//*[@id='{dropdown_id}']//li[@role='option' and normalize-space()='{text}']")
        else:
            if value:
                option_locator = ("xpath", f"//li[@role='option' and @data-value='{value}' and normalize-space()]")
            else:
                option_locator = ("xpath", f"//li[@role='option' and normalize-space()='{text}']")

        option = self._find_element_for_wait(option_locator)
        option.click(force=True)

    def __expected_texts(self, text: str) -> set[str]:
        """
        Google UI 문구 변경에 대응하기 위해 기대 문구의 허용 alias 집합을 반환합니다.

        Args:
            text (str): 테스트에서 기대하는 기준 문구입니다.

        Returns:
            set[str]: 기준 문구와 허용 가능한 대체 문구를 포함한 문자열 집합입니다.
        """
        aliases = {
            "Gmail 주소 선택하기": {"Gmail 주소 선택하기", "이메일 주소 만들기"},
            "Gmail 주소를 선택하거나 새 Gmail 주소를 만드세요.": {
                "Gmail 주소를 선택하거나 새 Gmail 주소를 만드세요.",
                "Google 계정에 로그인하려면 Gmail 주소를 만드세요.",
            },
            "보안문자 입력": {
                "보안문자 입력",
                "계정을 만들기 전에 일부 정보를 확인하세요",
                "전화번호를 추가하시겠습니까?",
            },
            "계정을 만들기 전에 일부 정보를 확인하세요": {
                "계정을 만들기 전에 일부 정보를 확인하세요",
                "계정을 만들기 전에 일부 정보를 확인하세요.",
            },
        }
        return aliases.get(text, {text})

    def __wait_until_title_text_matches(self, locator, header_text: str) -> bool:
        """
        제목 요소가 기대 문구 alias 중 하나를 포함할 때까지 기다립니다.

        Args:
            locator (LocatorSpec): 제목 요소를 찾기 위한 문자열 selector 또는 (by, value) tuple locator입니다.
            header_text (str): 제목에서 기대하는 기준 문구입니다.

        Returns:
            bool: timeout 안에 제목이 기대 문구 중 하나를 포함하면 True, 아니면 False입니다.
        """
        expected_texts = self.__expected_texts(header_text)
        title = self._find_element(locator)
        for expected_text in expected_texts:
            try:
                expect(title).to_contain_text(expected_text, timeout=10_000)
                return True
            except (AssertionError, PlaywrightTimeoutError):
                continue
        return False
