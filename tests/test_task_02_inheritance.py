import pytest
from src.task_02_inheritance import Vehicle, Car, ElectricCar, Bicycle


@pytest.fixture(autouse=True)
def reset_total():
    Vehicle.total_vehicles = 0
    yield
    Vehicle.total_vehicles = 0


def test_car_inherits_get_info():
    c = Car("Toyota", "Camry", 2020)
    assert c.get_info() == "2020 Toyota Camry"


def test_car_overrides_fuel_type():
    c = Car("Toyota", "Camry", 2020)
    assert c.fuel_type() == "gasoline"


def test_car_overrides_start():
    c = Car("Toyota", "Camry", 2020)
    assert c.start() == "Car engine roaring!"


def test_car_honk():
    c = Car("Toyota", "Camry", 2020)
    assert c.honk() == "Beep beep!"


def test_electric_car_inherits_from_car_and_vehicle():
    e = ElectricCar("Tesla", "Model 3", 2023, 75)
    assert isinstance(e, Car)
    assert isinstance(e, Vehicle)


def test_electric_car_overrides_fuel_type():
    e = ElectricCar("Tesla", "Model 3", 2023, 75)
    assert e.fuel_type() == "electric"


def test_electric_car_overrides_start():
    e = ElectricCar("Tesla", "Model 3", 2023, 75)
    assert e.start() == "Electric motor humming silently..."


def test_electric_car_charge_status():
    e = ElectricCar("Tesla", "Model 3", 2023, 75)
    assert e.charge_status() == "Battery: 75kWh"


def test_bicycle_overrides_get_info():
    b = Bicycle("Trek", "Bicycle", 2022, 21)
    assert b.get_info() == "2022 Trek Bicycle (21 gears)"


def test_total_vehicles_increments_for_all():
    Car("Toyota", "Camry", 2020)
    ElectricCar("Tesla", "Model 3", 2023, 75)
    Bicycle("Trek", "FX3", 2022, 21)
    assert Vehicle.total_vehicles == 3


def test_get_total_classmethod():
    Car("Toyota", "Camry", 2020)
    Car("Honda", "Civic", 2021)
    assert Vehicle.get_total() == 2


def test_isinstance_car_is_vehicle():
    c = Car("Toyota", "Camry", 2020)
    assert isinstance(c, Vehicle)


def test_isinstance_electric_car_is_car_and_vehicle():
    e = ElectricCar("Tesla", "Model 3", 2023, 75)
    assert isinstance(e, Car)
    assert isinstance(e, Vehicle)


def test_isinstance_bicycle_is_not_car():
    b = Bicycle("Trek", "FX3", 2022, 21)
    assert not isinstance(b, Car)


def test_electric_car_mro():
    mro = ElectricCar.__mro__
    assert Car in mro
    assert Vehicle in mro
    assert object in mro
    assert mro.index(Car) < mro.index(Vehicle) < mro.index(object)


def test_str_returns_get_info():
    c = Car("Toyota", "Camry", 2020)
    assert str(c) == "2020 Toyota Camry"

    b = Bicycle("Trek", "Bicycle", 2022, 21)
    assert str(b) == "2022 Trek Bicycle (21 gears)"
