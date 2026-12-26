from pages.search_page import SearchPage


def test_search_cars_success(driver):
    search_page = SearchPage(driver)

    search_page.fill_city("Tel Aviv")
    search_page.select_available_date_range()
    search_page.submit_search()

    assert search_page.wait_for_results() > 0
    assert "city=Tel+Aviv" in driver.current_url


def test_search_submit_disabled_without_dates(driver):
    search_page = SearchPage(driver)

    search_page.fill_city("Tel Aviv")

    assert search_page.is_submit_enabled() is False


def test_search_submit_disabled_without_city(driver):
    search_page = SearchPage(driver)

    search_page.select_available_date_range()

    assert search_page.is_submit_enabled() is False
