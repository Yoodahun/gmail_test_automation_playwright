class GmailHomePageLocator:
    HOME_IMAGE = ("xpath", "//a[@aria-label='새 탭에서 Google Gmail 페이지' or normalize-space()='Gmail']")
    LOGIN_BUTTON = ("xpath", "//a[contains(@href, 'accounts.google.com/AccountChooser')]")
    COOKIE_ACCEPT_BUTTON = ("xpath", "//button[.//span[normalize-space()='동의함']]")
