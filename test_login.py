import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://icarro-v1.netlify.app/login"


@pytest.fixture
def driver_browser():
    driver = webdriver.Chrome()
    driver.get(URL)

    yield driver

    driver.quit()


def test_login(driver_browser):
    wait = WebDriverWait(driver_browser, 2)
    wait.until(EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "[name='username']"))).send_keys("timuschan@gmail.com")
    driver_browser.find_element(By.CSS_SELECTOR, "[name='password']").send_keys("Manuel12345$")
    driver_browser.find_element(By.CSS_SELECTOR, "[type='submit']").click()
    driver_browser.find_element(By.CSS_SELECTOR, "a[href='/search']").click()
    # wait.until(EC.visibility_of_element_located(
    #     (By.XPATH, "//button[normalize-space()='Log out']"))).click()
