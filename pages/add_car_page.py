from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import Select, WebDriverWait

from models.car import Car
from pages.base_page import BasePage


class AddCarPage(BasePage):
    LET_CAR_WORK_NAV_LINK = (By.CSS_SELECTOR, "a.navigation-link[href='/let-car-work']")
    CITY_INPUT = (By.CSS_SELECTOR, "#city")
    MAKE_INPUT = (By.CSS_SELECTOR, "input[name='manufacture']")
    MODEL_INPUT = (By.CSS_SELECTOR, "input[name='model']")
    YEAR_INPUT = (By.CSS_SELECTOR, "input[name='year']")
    FUEL_SELECT = (By.CSS_SELECTOR, "select[name='fuel']")
    GEAR_SELECT = (By.CSS_SELECTOR, "select[name='gear']")
    WD_SELECT = (By.CSS_SELECTOR, "select[name='wheelsDrive']")
    DOORS_INPUT = (By.CSS_SELECTOR, "input[name='doors']")
    SEATS_INPUT = (By.CSS_SELECTOR, "input[name='seats']")
    CAR_CLASS_INPUT = (By.CSS_SELECTOR, "input[name='carClass']")
    SERIAL_NUMBER_INPUT = (By.CSS_SELECTOR, "input[name='serialNumber']")
    PRICE_INPUT = (By.CSS_SELECTOR, "input[name='pricePerDay']")
    ABOUT_INPUT = (By.CSS_SELECTOR, "textarea[name='about']")
    IMAGE_INPUT = (By.CSS_SELECTOR, "input[name='image']")
    PHOTO_FILE_INPUT = (By.CSS_SELECTOR, "#photo-file")
    SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    SEATS_ERROR = (By.CSS_SELECTOR, "input[name='seats'] ~ div.error")
    PRICE_ERROR = (By.CSS_SELECTOR, "input[name='pricePerDay'] ~ div.error")

    def open_add_car_form(self):
        self.click(self.LET_CAR_WORK_NAV_LINK)
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.MAKE_INPUT)
        )

    def select_city(self, city):
        self.fill(self.CITY_INPUT, city)
        option = (
            By.CSS_SELECTOR,
            f"div[role='option'][data-testid='city-option'][data-value='{city}']",
        )
        try:
            element = WebDriverWait(self.driver, 3).until(
                expected_conditions.visibility_of_element_located(option)
            )
            element.click()
        except TimeoutException:
            pass

    def fill_make(self, make):
        self.fill(self.MAKE_INPUT, make)

    def fill_model(self, model):
        self.fill(self.MODEL_INPUT, model)

    def fill_year(self, year):
        self.fill(self.YEAR_INPUT, year)

    def select_fuel(self, fuel):
        Select(self.find(self.FUEL_SELECT)).select_by_visible_text(fuel)

    def select_gear(self, gear):
        Select(self.find(self.GEAR_SELECT)).select_by_visible_text(gear)

    def select_wheels_drive(self, wheels_drive):
        Select(self.find(self.WD_SELECT)).select_by_visible_text(wheels_drive)

    def fill_doors(self, doors):
        self.fill(self.DOORS_INPUT, doors)

    def fill_seats(self, seats):
        self.fill(self.SEATS_INPUT, seats)

    def fill_car_class(self, car_class):
        self.fill(self.CAR_CLASS_INPUT, car_class)

    def fill_serial_number(self, serial_number):
        self.fill(self.SERIAL_NUMBER_INPUT, serial_number)

    def fill_price(self, price):
        self.fill(self.PRICE_INPUT, price)

    def fill_about(self, about):
        self.fill(self.ABOUT_INPUT, about)

    def fill_image(self, image):
        self.fill(self.IMAGE_INPUT, image)

    def upload_photo(self, file_path):
        self.find(self.PHOTO_FILE_INPUT).send_keys(str(file_path))

    def fill_car_form(self, car: Car):
        self.select_city(car.city)
        self.fill_make(car.make)
        self.fill_model(car.model)
        self.fill_year(car.year)
        self.select_fuel(car.fuel)
        self.select_gear(car.gear)
        self.select_wheels_drive(car.wheels_drive)
        self.fill_doors(car.doors)
        self.fill_seats(car.seats)
        self.fill_car_class(car.car_class)
        self.fill_serial_number(car.serial_number)
        self.fill_price(car.price)
        self.fill_about(car.about)
        if car.image:
            self.fill_image(car.image)

    def submit_car(self):
        self.click(self.SUBMIT_BTN)

    def is_submit_enabled(self):
        return self.find(self.SUBMIT_BTN).is_enabled()

    def _wait_for_text(self, locator, timeout=3):
        try:
            element = WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_element_located(locator)
            )
            return element.text
        except TimeoutException:
            return ""

    def wait_for_form_reset(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: self.find(self.MAKE_INPUT).get_attribute("value") == ""
                and self.find(self.MODEL_INPUT).get_attribute("value") == ""
                and self.find(self.SERIAL_NUMBER_INPUT).get_attribute("value") == ""
            )
            return True
        except TimeoutException:
            return False

    def get_seats_error(self):
        return self._wait_for_text(self.SEATS_ERROR, timeout=3)

    def get_price_error(self):
        return self._wait_for_text(self.PRICE_ERROR, timeout=3)
