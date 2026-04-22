class GmailHomePageLocator:
    """
    Gmail 홈 화면에서 사용하는 locator 상수를 정의합니다.

    Attributes:
        HOME_IMAGE (tuple[str, str]): Gmail 홈 화면 식별 요소 locator입니다.
        LOGIN_BUTTON (tuple[str, str]): Google 로그인 페이지를 여는 로그인 버튼 locator입니다.
        COOKIE_ACCEPT_BUTTON (tuple[str, str]): 쿠키 동의 버튼 locator입니다.
    """

    HOME_IMAGE = ("xpath", "//a[@aria-label='새 탭에서 Google Gmail 페이지' or normalize-space()='Gmail']")
    LOGIN_BUTTON = ("xpath", "//a[contains(@href, 'accounts.google.com/AccountChooser')]")
    COOKIE_ACCEPT_BUTTON = ("xpath", "//button[.//span[normalize-space()='동의함']]")
