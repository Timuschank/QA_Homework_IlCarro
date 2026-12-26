import logging
import re
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from pages.login_page import LoginPage
from tests.test_login import VALID_EMAIL, VALID_PASSWORD
from utils.logger_config import configure_logger
from utils.selenium_listener import SeleniumEventListener

logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"


@pytest.fixture(scope="session", autouse=True)
def setup_logging():
    configure_logger()


@pytest.fixture(scope="function")
def driver():
    logger.info("Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(3)
    # driver.maximize_window()
    driver.get("https://icarro-v1.netlify.app")

    yield EventFiringWebDriver(driver, SeleniumEventListener())

    logger.info("End driver")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture(scope="function", autouse=True)
def save_screenshot_on_failure(request):
    yield

    setup_report = getattr(request.node, "rep_setup", None)
    call_report = getattr(request.node, "rep_call", None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    active_driver = request.node.funcargs.get("authenticated_driver") or request.node.funcargs.get("driver")
    if active_driver is None:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_test_name = re.sub(r'[<>:"/\\|?*]', "_", request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)
    if active_driver.save_screenshot(str(screenshot_path)):
        logger.info("Screenshot saved: %s", screenshot_path)


@pytest.fixture(scope="function")
def authenticated_driver(driver):
    login_page = LoginPage(driver)
    logger.info("Logging in user")
    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()
    login_page.submit_sign_in()
    return driver
