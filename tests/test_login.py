from pages.login_page import LoginPage

VALID_EMAIL = 'timuschan@gmail.com'
VALID_PASSWORD = 'Manuel12345$'
INVALID_EMAIL = 'tngmail.com'
INVALID_PASSWORD = 'Manuel12345$234534r'


def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()

    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()
    login_page.submit_sign_in()

    assert login_page.is_logged_in() is True


def test_login_with_wrong_email(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()

    login_page.fill_email(INVALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)

    assert login_page.get_error_message() == 'Wrong email format'


def test_login_with_wrong_password(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()

    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(INVALID_PASSWORD)
    login_page.submit_login()

    assert 'Login or Password incorrect' in login_page.get_alert_popup()
    login_page.close_error_popup()


def test_login_with_unregistered_user(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()

    login_page.fill_email('tim234324512@gmail.com')
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()

    assert 'Login or Password incorrect' in login_page.get_alert_popup()
    login_page.close_error_popup()
