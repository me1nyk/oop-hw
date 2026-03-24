"""
Task 2 — Inheritance
Concepts: super(), method overriding, IS-A relationship, class attributes,
          classmethod, isinstance(), MRO, __str__
"""
from functools import total_ordering


class Vehicle:
    total_vehicles = 0  # class attribute — shared across ALL Vehicle instances and subclasses

    def __init__(self, make, model, year) -> None:
        """
        Store make, model, year as instance attributes.
        Also increment the class attribute total_vehicles by 1.
        """
        self.make = make
        self.model = model
        self.year = year
        Vehicle.total_vehicles += 1

    def get_info(self) -> str:
        """Return a string in the format: "2020 Toyota Camry"  (year make model)"""
        return f"{self.year} {self.make} {self.model}"

    def fuel_type(self) -> str:
        """Return the string "unknown"."""
        return "unknown"

    def start(self):
        """Return the string "Vehicle starting..."."""
        return "Vehicle starting..."

    @classmethod
    def get_total(cls) -> int:
        """Return the current value of total_vehicles."""
        return cls.total_vehicles

    def __str__(self) -> object:
        """Return the same string as get_info()."""
        return self.get_info()


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors=4) -> None:
        """
        Call super().__init__() to reuse Vehicle's init (stores make/model/year
        and increments total_vehicles).
        Then store num_doors as an instance attribute.
        """
        super().__init__(make, model, year)
        self.num_doors = num_doors

    def fuel_type(self):
        """Override: return "gasoline"."""
        return "gasoline"

    def start(self):
        """Override: return "Car engine roaring!"."""
        return "Car engine roaring!"

    def honk(self):
        """Return "Beep beep!"."""
        return "Beep beep!"


class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity):
        """
        Call super().__init__() to reuse Car's init.
        Then store battery_capacity as an instance attribute (int, in kWh).
        """
        super().__init__(make, model, year)
        self.battery_capacity = battery_capacity

    def fuel_type(self):
        """Override: return "electric"."""
        return "electric"

    def start(self):
        """Override: return "Electric motor humming silently..."."""
        return "Electric motor humming silently..."

    def charge_status(self):
        """Return a string in the format: "Battery: 75kWh"."""
        return f"Battery: {self.battery_capacity}kWh"


class Bicycle(Vehicle):
    def __init__(self, make, model, year, num_gears):
        """
        Call super().__init__() to reuse Vehicle's init.
        Then store num_gears as an instance attribute.
        """
        super().__init__(make, model, year)
        self.num_gears = num_gears
    def fuel_type(self):
        """Override: return "human-powered"."""
        return "human-powered"

    def start(self):
        """Override: return "Pedaling away!"."""
        return "Pedaling away!"

    def get_info(self):
        """
        Override: return a string in the format:
            "2022 Trek Bicycle (21 gears)"
        """
        return f"{self.year} {self.make} {self.model} ({self.num_gears} gears)"
