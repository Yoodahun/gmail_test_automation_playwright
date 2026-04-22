import time

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect

from src.base_page import BasePage
from src.web.locators.google_signup_page_locator import GoogleSignUpPageLocator


class GoogleSignUpPage(BasePage):
    """
    구글 회원가입 페이지입니다.
    """

    def __init__(self, driver: Page, platform: str = "web"):
        super().__init__(driver)
        self.custom_gender_flag = False
        self.platform = platform
        self.locator = GoogleSignUpPageLocator()

    def check_title_text(self, header_text: str) -> bool:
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
        time.sleep(0.3)
        try:
            text = self._get_text(("xpath", '//*[@id="headingSubtext"]/span'))
            self.logger.info("화면별 서브헤더 텍스트 : %s", text)
            return text in self.__expected_texts(sub_text)
        except PlaywrightTimeoutError:
            return False

    def get_error_message(self) -> str:
        return self._get_text(self.locator.WARNING_MESSAGE)

    def click_next_button(self):
        time.sleep(0.3)
        self._click(self.locator.BUTTON_NEXT)

    def input_lastname(self, lastname: str):
        self._input(self.locator.INPUT_LAST_NAME_FIELD, lastname)

    def input_firstname(self, firstname: str):
        self._input(self.locator.INPUT_FIRST_NAME_FIELD, firstname)

    def input_year(self, year: str = "2002"):
        time.sleep(0.3)
        self._input(self.locator.INPUT_YEAR_FIELD, year)

    def input_month(self, month: str = "11"):
        time.sleep(0.3)
        if month:
            self.__select_dropdown_option(self.locator.SELECT_MONTH_FIELD, value=month)

    def input_day(self, day: str = "7"):
        time.sleep(0.3)
        self._input(self.locator.INPUT_DAY_FIELD, day)

    def input_gender(self, gender: str, custom_gender: str = "", gender_pronoun: str = ""):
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
        time.sleep(0.3)
        self._click(self.locator.LABEL_CREATE_MY_GMAIL_ADDRESS, force=True)
        self._input(self.locator.INPUT_GMAIL_ADDRESS_FIELD, mail_address)

    def input_pasword_and_password_again(self, password):
        self.input_password(password)
        self.input_password_again(password)

    def input_password(self, password: str):
        self._input(self.locator.INPUT_PASSWORD_FILED, password)

    def input_password_again(self, password: str):
        self._input(self.locator.INPUT_PASSWORD_CONFIRM_FILED, password)

    def click_view_password(self):
        time.sleep(0.3)
        self._click(self.locator.CHECKBOX_VIEW_PASWORD)

    def get_password(self) -> str:
        time.sleep(0.5)
        return self._find_element_for_wait(self.locator.INPUT_PASSWORD_FILED).input_value()

    def get_password_again_field(self) -> str:
        return self._find_element_for_wait(self.locator.INPUT_PASSWORD_CONFIRM_FILED).input_value()

    def check_name_error_message(self, text: str) -> bool:
        return self.__check_error_message(text, "name")

    def check_date_error_message(self, text: str) -> bool:
        return self.__check_error_message(text, "date")

    def check_gender_error_message(self, text: str) -> bool:
        if self.custom_gender_flag:
            return self.__check_error_message(text, "genderpronoun")
        return self.__check_error_message(text, "gender")

    def check_custom_gender_input_error_message(self, text: str) -> bool:
        try:
            error_message = self._find_element_for_wait(self.locator.CUSTOM_GENDER_ERROR_MESSAGE).inner_text()
            self.logger.info(error_message)
            return text in error_message
        except PlaywrightTimeoutError:
            return text in self._find_element(("tag name", "body")).inner_text()

    def check_mail_address_error_message(self, text: str) -> bool:
        try:
            error_message = self._get_text(self.locator.ADDRESS_ERROR_MESSAGE)
            self.logger.info(error_message)
            return text in error_message
        except PlaywrightTimeoutError:
            return False

    def check_password_error_message(self, text: str) -> bool:
        try:
            time.sleep(0.5)
            password_error = self._get_text(self.locator.PASSWORD_ERROR_MESSAGE)
            self.logger.info(password_error)
            return text in password_error
        except PlaywrightTimeoutError:
            return False

    def __check_error_message(self, text: str, locator_sub_text: str) -> bool:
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
        expected_texts = self.__expected_texts(header_text)
        title = self._find_element(locator)
        for expected_text in expected_texts:
            try:
                expect(title).to_contain_text(expected_text, timeout=10_000)
                return True
            except (AssertionError, PlaywrightTimeoutError):
                continue
        return False
