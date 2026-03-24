class Vehicle:
    total_vehicles = 0

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        Vehicle.total_vehicles += 1

    def get_info(self):
        return f"{self.year} {self.make} {self.model}"

    def fuel_type(self):
        return "unknown"

    def start(self):
        return "Vehicle starting..."

    @classmethod
    def get_total(cls):
        return cls.total_vehicles

    def __str__(self):
        return self.get_info()


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors=4):
        super().__init__(make, model, year)
        self.num_doors = num_doors

    def fuel_type(self):
        return "gasoline"

    def start(self):
        return "Car engine roaring!"

    def honk(self):
        return "Beep beep!"


class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity, num_doors=4):
        super().__init__(make, model, year, num_doors)
        self.battery_capacity = battery_capacity

    def fuel_type(self):
        return "electric"

    def start(self):
        return "Electric motor humming silently..."

    def charge_status(self):
        return f"Battery: {self.battery_capacity}kWh"


class Bicycle(Vehicle):
    def __init__(self, make, model, year, num_gears):
        super().__init__(make, model, year)
        self.num_gears = num_gears

    def fuel_type(self):
        return "human-powered"

    def start(self):
        return "Pedaling away!"

    def get_info(self):
        return f"{self.year} {self.make} Bicycle ({self.num_gears} gears)"