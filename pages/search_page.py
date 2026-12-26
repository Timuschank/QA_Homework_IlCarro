from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class SearchPage(BasePage):
    CITY_INPUT = (By.CSS_SELECTOR, "#city")
    DATES_INPUT = (By.CSS_SELECTOR, "#dates")
    DATE_PICKER_POPOVER = (By.CSS_SELECTOR, "#daterange-popover")
    AVAILABLE_DAYS = (
        By.CSS_SELECTOR,
        "#daterange-popover button.rdrDay:not(.rdrDayDisabled):not(.rdrDayPassive)",
    )
    SUBMIT_BTN = (By.CSS_SELECTOR, "button.btn.btn--primary[type='submit']")
    CAR_CARDS = (By.CSS_SELECTOR, "div.car-card[role='article']")

    def fill_city(self, city):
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

    def open_date_picker(self):
        self.click(self.DATES_INPUT)
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.DATE_PICKER_POPOVER)
        )

    def select_available_date_range(self, start_index=1, end_index=3):
        self.open_date_picker()
        days = WebDriverWait(self.driver, 5).until(
            expected_conditions.presence_of_all_elements_located(self.AVAILABLE_DAYS)
        )
        days[start_index].click()
        days[end_index].click()

    def submit_search(self):
        self.click(self.SUBMIT_BTN)

    def is_submit_enabled(self):
        return self.find(self.SUBMIT_BTN).is_enabled()

    def wait_for_results(self, timeout=20):
        try:
            WebDriverWait(self.driver, timeout).until(
                expected_conditions.visibility_of_element_located(self.CAR_CARDS)
            )
            return len(self.driver.find_elements(*self.CAR_CARDS))
        except TimeoutException:
            return 0
