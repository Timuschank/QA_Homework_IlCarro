from dataclasses import dataclass


@dataclass
class Car:
    city: str
    make: str
    model: str
    year: str
    fuel: str
    seats: str
    car_class: str
    serial_number: str
    price: str
    gear: str = ""
    wheels_drive: str = ""
    doors: str = ""
    about: str = ""
    image: str = ""
