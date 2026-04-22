class GoogleSignUpPageLocator:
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
        '//div[contains(@id, "selection") and contains(text(), "Gmail 주소 만들기")]',
    )
    INPUT_GMAIL_ADDRESS_FIELD = ("name", "Username")
    ADDRESS_ERROR_MESSAGE = ("xpath", '//div[contains(@class, "Ekjuhf") and contains(@class, "Jj6Lae") and @jsname="B34EJ"]')

    INPUT_PASSWORD_FILED = ("name", "Passwd")
    INPUT_PASSWORD_CONFIRM_FILED = ("name", "PasswdAgain")
    CHECKBOX_VIEW_PASWORD = ("xpath", '//div[contains(@id, "selection")]')
    PASSWORD_ERROR_MESSAGE = ("xpath", '//div[@id="confirm-passwd"]/../../../../following-sibling::div//span')

    WARNING_MESSAGE = ("xpath", '//div[@aria-atomic="true" and @aria-live="assertive"]//div')
