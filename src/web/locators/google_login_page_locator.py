class GoogleLoginPageLocator:
    """
    Google 로그인 화면에서 사용하는 locator 상수를 정의합니다.

    Attributes:
        LOGIN_PAGE_HEADER_TEXT (tuple[str, str]): 로그인 화면 헤더 텍스트 locator입니다.
        CREATE_ACCOUNT_BUTTON (tuple[str, str]): 계정 만들기 메뉴 버튼 locator입니다.
        CREATE_ACCOUNT_OPTION_PERSONAL (tuple[str, str]): 개인용 계정 만들기 옵션 locator입니다.
    """

    LOGIN_PAGE_HEADER_TEXT = ("id", "headingText")

    CREATE_ACCOUNT_BUTTON = ("xpath", "//button[@aria-expanded='false']")
    CREATE_ACCOUNT_OPTION_PERSONAL = ("xpath", '//span[contains(text(), "개인용")]//parent::li')
