from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    REGISTER_NAV_LINK = (By.CSS_SELECTOR, "[href='/register']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    NAME_INPUT = (By.CSS_SELECTOR, "input[name='firstName']")
    LASTNAME_INPUT = (By.CSS_SELECTOR, "input[name='lastName']")
    CHECKBOX_INPUT = (By.ID, "terms-of-use")
    REGISTER_BTN = (By.CSS_SELECTOR, "[type='submit']")
    REGISTERED_BTN = (By.CSS_SELECTOR, ".modal-content button")
    SIGN_OUT_BTN = (By.XPATH, "//button[normalize-space()='Log out']")
    EMAIL_ERROR_MESSAGE = (By.CSS_SELECTOR, "input[name='username'] + div.error")
    PASSWORD_ERROR_MESSAGE = (By.CSS_SELECTOR, "input[name='password'] + div.error")
    EXISTS_ERROR_MESSAGE = ((By.XPATH, "//p[contains(text(), 'User already exists')]"))

    def open_register_form(self):
        self.click(self.REGISTER_NAV_LINK)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def fill_name(self, name):
        self.fill(self.NAME_INPUT, name)

    def fill_lastname(self, lastname):
        self.fill(self.LASTNAME_INPUT, lastname)

    def fill_checkbox(self):
        self.click(self.CHECKBOX_INPUT)

    def submit_register(self):
        self.click(self.REGISTER_BTN)

    def submit_after_register_sign_in(self):
        self.click(self.REGISTERED_BTN)

    def is_logged_in(self):

        try:
            WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutError:
            return False

    def get_email_error_message(self):

        try:
            WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(self.EMAIL_ERROR_MESSAGE)
            )
            return True
        except TimeoutError:
            return False

    def get_password_error_message(self):

        try:
            element = WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(self.PASSWORD_ERROR_MESSAGE)
            )
            return True
        except TimeoutError:
            return False

    def get_exists_error_message(self):

        try:
            element = WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(self.EXISTS_ERROR_MESSAGE)
            )
            return element.text
        except TimeoutError:
            return ''
