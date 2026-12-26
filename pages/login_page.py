from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BTN = (By.CSS_SELECTOR, "[type='submit']")
    OK_BTN = (By.LINK_TEXT, "OK")
    ERROR_OK_BTN = (By.XPATH, "//button[normalize-space()='OK']")
    SIGN_OUT_BTN = (By.XPATH, "//button[normalize-space()='Log out']")
    ALERT_POPUP = (By.XPATH, "//p[contains(text(), 'Login or Password incorrect')]")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "input[name='username'] + div.error")

    def open_login_form(self):
        self.click(self.LOGIN_NAV_LINK)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def submit_login(self):
        self.click(self.LOGIN_BTN)

    def submit_sign_in(self):
        self.click(self.OK_BTN)

    def close_error_popup(self):
        self.click(self.ERROR_OK_BTN)

    def is_logged_in(self):

        try:
            WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutError:
            return False

    def get_error_message(self):

        try:
            element = WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(self.ERROR_MESSAGE)
            )
            return element.text
        except TimeoutError:
            return ''

    def get_alert_popup(self):

        try:
            element = WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(self.ALERT_POPUP)
            )
            return element.text
        except TimeoutError:
            return ''
