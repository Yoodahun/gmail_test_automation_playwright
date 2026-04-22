class GoogleSignUpPageLocator:
    """
    Google 회원가입 화면에서 사용하는 locator 상수를 정의합니다.

    Attributes:
        BUTTON_NEXT (tuple[str, str]): 다음 버튼 locator입니다.
        INPUT_LAST_NAME_FIELD (tuple[str, str]): 성 입력 필드 locator입니다.
        INPUT_FIRST_NAME_FIELD (tuple[str, str]): 이름 입력 필드 locator입니다.
        INPUT_YEAR_FIELD (tuple[str, str]): 연도 입력 필드 locator입니다.
        SELECT_MONTH_FIELD (tuple[str, str]): 월 드롭다운 locator입니다.
        INPUT_DAY_FIELD (tuple[str, str]): 일 입력 필드 locator입니다.
        SELECT_GENDER_FIELD (tuple[str, str]): 성별 드롭다운 locator입니다.
        INPUT_CUSTOM_GENDER_FIELD (tuple[str, str]): 맞춤 성별 입력 필드 locator입니다.
        CUSTOM_GENDER_ERROR_MESSAGE (tuple[str, str]): 맞춤 성별 에러 메시지 locator입니다.
        LABEL_CREATE_MY_GMAIL_ADDRESS (tuple[str, str]): 내 Gmail 주소 만들기 라벨 locator입니다.
        INPUT_GMAIL_ADDRESS_FIELD (tuple[str, str]): Gmail 주소 입력 필드 locator입니다.
        ADDRESS_ERROR_MESSAGE (tuple[str, str]): Gmail 주소 에러 메시지 locator입니다.
        INPUT_PASSWORD_FILED (tuple[str, str]): 비밀번호 입력 필드 locator입니다.
        INPUT_PASSWORD_CONFIRM_FILED (tuple[str, str]): 비밀번호 확인 입력 필드 locator입니다.
        CHECKBOX_VIEW_PASWORD (tuple[str, str]): 비밀번호 보기 체크박스 locator입니다.
        PASSWORD_ERROR_MESSAGE (tuple[str, str]): 비밀번호 에러 메시지 locator입니다.
        WARNING_MESSAGE (tuple[str, str]): 화면 경고 메시지 locator입니다.
    """

    BUTTON_NEXT = ("xpath", '//span[contains(text(), "다음")]//parent::button')

    INPUT_LAST_NAME_FIELD = ("id", "lastName")
    INPUT_FIRST_NAME_FIELD = ("id", "firstName")

    INPUT_YEAR_FIELD = ("id", "year")
    SELECT_MONTH_FIELD = ("id", "month")
    INPUT_DAY_FIELD = ("id", "day")
    SELECT_GENDER_FIELD = ("id", "gender")
    INPUT_CUSTOM_GENDER_FIELD = ("id", "customGender")
    CUSTOM_GENDER_ERROR_MESSAGE = (
        "xpath",
        '//div[contains(@class, "Ekjuhf") and contains(@class, "Jj6Lae") and @jsname="B34EJ" and contains(text(), "성별")]',
    )

    LABEL_CREATE_MY_GMAIL_ADDRESS = (
        "xpath",
        '//*[normalize-space()="내 Gmail 주소 만들기"]',
    )
    INPUT_GMAIL_ADDRESS_FIELD = ("name", "Username")
    ADDRESS_ERROR_MESSAGE = ("xpath", '//div[contains(@class, "Ekjuhf") and contains(@class, "Jj6Lae") and @jsname="B34EJ"]')

    INPUT_PASSWORD_FILED = ("name", "Passwd")
    INPUT_PASSWORD_CONFIRM_FILED = ("name", "PasswdAgain")
    CHECKBOX_VIEW_PASWORD = ("xpath", '//div[contains(@id, "selection")]')
    PASSWORD_ERROR_MESSAGE = ("xpath", '//div[@id="confirm-passwd"]/../../../../following-sibling::div//span')

    WARNING_MESSAGE = ("xpath", '//div[@aria-atomic="true" and @aria-live="assertive"]//div')
