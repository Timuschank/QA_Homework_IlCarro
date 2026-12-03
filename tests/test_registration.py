from pages.registration_page import RegistrationPage

VALID_EMAIL = 'timuschan@gmail.com'
VALID_PASSWORD = 'Manuel12345$'
INVALID_EMAIL = 'tngmail.com'
INVALID_PASSWORD = 'Manuel12345$234534r'
VALID_NAME = 'Van'
VALID_LASTNAME = 'Gog'


def test_registration_success(driver):
    register_page = RegistrationPage(driver)

    register_page.open_register_form()

    register_page.fill_email(VALID_EMAIL)
    register_page.fill_password(VALID_PASSWORD)
    register_page.fill_name(VALID_NAME)
    register_page.fill_lastname(VALID_LASTNAME)
    register_page.fill_checkbox()

    register_page.submit_register()
    register_page.submit_after_register_sign_in()

    assert register_page.is_logged_in() is True


# def test_registration_success(driver):
#     register_page = RegistrationPage(driver)
#
#     register_page.open_register_form()
#
#     register_page.fill_email(VALID_EMAIL)
#     register_page.fill_password(VALID_PASSWORD)
#     register_page.fill_name(VALID_NAME)
#     register_page.fill_lastname(VALID_LASTNAME)
#     register_page.fill_checkbox()
#
#     register_page.submit_register()
#     register_page.submit_after_register_sign_in()
#
#     assert register_page.is_logged_in() is True
#
#
# def test_registration_success(driver):
#     register_page = RegistrationPage(driver)
#
#     register_page.open_register_form()
#
#     register_page.fill_email(VALID_EMAIL)
#     register_page.fill_password(VALID_PASSWORD)
#     register_page.fill_name(VALID_NAME)
#     register_page.fill_lastname(VALID_LASTNAME)
#     register_page.fill_checkbox()
#
#     register_page.submit_register()
#     register_page.submit_after_register_sign_in()
#
#     assert register_page.is_logged_in() is True
#
#
# def test_registration_success(driver):
#     register_page = RegistrationPage(driver)
#
#     register_page.open_register_form()
#
#     register_page.fill_email(VALID_EMAIL)
#     register_page.fill_password(VALID_PASSWORD)
#     register_page.fill_name(VALID_NAME)
#     register_page.fill_lastname(VALID_LASTNAME)
#     register_page.fill_checkbox()
#
#     register_page.submit_register()
#     register_page.submit_after_register_sign_in()
#
#     assert register_page.is_logged_in() is True
#