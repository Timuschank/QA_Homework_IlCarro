import random

from pages.registration_page import RegistrationPage

VALID_NAME = 'Van'
VALID_LASTNAME = 'Gog'
VALID_EMAIL = 'timuschan@gmail.com'
VALID_PASSWORD = 'Manuel12345$'
INVALID_EMAIL = 'tngmail.com'
INVALID_PASSWORD = '111'


def test_registration_success(driver):
    register_page = RegistrationPage(driver)

    register_page.open_register_form()

    rand_integer = random.randint(1, 900000)
    random_valid_email = f'timuschan+{rand_integer}@gmail.com'

    register_page.fill_email(random_valid_email)
    register_page.fill_password(VALID_PASSWORD)
    register_page.fill_name(VALID_NAME)
    register_page.fill_lastname(VALID_LASTNAME)
    register_page.fill_checkbox()

    register_page.submit_register()
    register_page.submit_after_register_sign_in()

    assert register_page.is_logged_in() is True


def test_registration_with_invalid_email(driver):
    register_page = RegistrationPage(driver)

    register_page.open_register_form()

    register_page.fill_email(INVALID_EMAIL)
    register_page.fill_name(VALID_NAME)

    assert register_page.get_email_error_message() is True


def test_registration_with_invalid_password(driver):
    register_page = RegistrationPage(driver)

    register_page.open_register_form()

    register_page.fill_password(INVALID_PASSWORD)
    register_page.fill_name(VALID_NAME)

    assert register_page.get_password_error_message() is True


def test_registration_with_existing_email(driver):
    register_page = RegistrationPage(driver)

    register_page.open_register_form()

    register_page.fill_email(VALID_EMAIL)
    register_page.fill_password(VALID_PASSWORD)
    register_page.fill_name(VALID_NAME)
    register_page.fill_lastname(VALID_LASTNAME)
    register_page.fill_checkbox()

    register_page.submit_register()

    assert 'User already exists' in register_page.get_exists_error_message()
