from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BTN = (By.CSS_SELECTOR, "[type='submit']")
    OK_BTN = (By.LINK_TEXT, "OK")
    SIGN_OUT_BTN = (By.XPATH, "//button[normalize-space()='Log out']")
    ALERT_POPUP = (By.XPATH, "//p[contains(text(), 'Login or Password incorrect')]")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "input[name='username'] + div.error")

    def __init__(self, driver):
        self.driver = driver

    def open_login_form(self):
        self.driver.find_element(*self.LOGIN_NAV_LINK).click()

    def fill_email(self, email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def fill_password(self, password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def submit_login(self):
        self.driver.find_element(*self.LOGIN_BTN).click()

    def submit_sign_in(self):
        self.driver.find_element(*self.OK_BTN).click()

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
