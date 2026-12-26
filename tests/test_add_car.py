import random
from pathlib import Path

from models.car import Car
from pages.add_car_page import AddCarPage

PHOTO_PATH = Path(__file__).resolve().parents[1] / "models" / "auto_example.jpg"


def test_add_car_success(authenticated_driver):
    suffix = random.randint(100000, 9999999)
    add_car_page = AddCarPage(authenticated_driver)
    car = Car(
        city="Tel Aviv",
        make="Toyota",
        model="Corolla",
        year="2020",
        fuel="Petrol",
        gear="Automatic",
        wheels_drive="FWD",
        doors="4",
        seats="5",
        car_class="Sedan",
        serial_number=f"IL-{suffix}",
        price="50",
        about="Clean test car",
    )

    add_car_page.open_add_car_form()
    add_car_page.fill_car_form(car)
    add_car_page.upload_photo(PHOTO_PATH)
    add_car_page.submit_car()

    assert add_car_page.wait_for_form_reset() is True


def test_add_car_submit_disabled_when_empty(authenticated_driver):
    add_car_page = AddCarPage(authenticated_driver)

    add_car_page.open_add_car_form()

    assert add_car_page.is_submit_enabled() is False


def test_add_car_invalid_seats(authenticated_driver):
    add_car_page = AddCarPage(authenticated_driver)

    add_car_page.open_add_car_form()
    add_car_page.fill_seats("0")
    add_car_page.click(add_car_page.PRICE_INPUT)

    assert "greater than or equal to 1" in add_car_page.get_seats_error()
    assert add_car_page.is_submit_enabled() is False


def test_add_car_invalid_price(authenticated_driver):
    add_car_page = AddCarPage(authenticated_driver)

    add_car_page.open_add_car_form()
    add_car_page.fill_price("0")
    add_car_page.click(add_car_page.SEATS_INPUT)

    assert "greater than or equal to 1" in add_car_page.get_price_error()
    assert add_car_page.is_submit_enabled() is False
