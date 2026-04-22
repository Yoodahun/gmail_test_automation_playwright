class GoogleLoginPageLocator:
    LOGIN_PAGE_HEADER_TEXT = ("id", "headingText")

    CREATE_ACCOUNT_BUTTON = ("xpath", "//button[@aria-expanded='false']")
    CREATE_ACCOUNT_OPTION_PERSONAL = ("xpath", '//span[contains(text(), "개인용")]//parent::li')
