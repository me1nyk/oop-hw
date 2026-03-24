"""
Task 2 — Inheritance
Concepts: super(), method overriding, IS-A relationship, class attributes,
          classmethod, isinstance(), MRO, __str__
"""


class Vehicle:
    total_vehicles = 0  # class attribute — shared across ALL Vehicle instances and subclasses

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        Vehicle.total_vehicles += 1
        """
        Store make, model, year as instance attributes.
        Also increment the class attribute total_vehicles by 1.
        """
        #pass  # YOUR CODE HERE

    def get_info(self):
        return f"{self.year} {self.make} {self.model}"
        """Return a string in the format: "2020 Toyota Camry"  (year make model)"""
        pass  # YOUR CODE HERE

    def fuel_type(self):
        return "unknown"
        """Return the string "unknown"."""
        pass  # YOUR CODE HERE

    def start(self):
        return "Vehicle starting"

        """Return the string "Vehicle starting..."."""
        pass  # YOUR CODE HERE

    @classmethod
    def get_total(cls):
        return cls.total_vehicles
        Vehicle.get_total()
        """Return the current value of total_vehicles."""
        pass  # YOUR CODE HERE

    def __str__(self):
        return self.get_info()
        """Return the same string as get_info()."""
        pass  # YOUR CODE HERE


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors=4):
        super().__init__(make, model, year)
        total_vehicles = Vehicle.total_vehicles + 1

        self.num_doors = num_doors
        """
        Call super().__init__() to reuse Vehicle's init (stores make/model/year
        and increments total_vehicles).
        Then store num_doors as an instance attribute.
        """
        #pass  # YOUR CODE HERE

    def fuel_type(self):
        return "gasoline"
        """Override: return "gasoline"."""
        pass  # YOUR CODE HERE

    def start(self):
        return "Car engine roaring!"
        """Override: return "Car engine roaring!"."""
        pass  # YOUR CODE HERE

    def honk(self):
        return "Beep beep!"
        """Return "Beep beep!"."""
        pass  # YOUR CODE HERE


class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity, num_doors=4):
        super().__init__(make,model,year)
        self.battery_capacity = int(battery_capacity)
        """
        Call super().__init__() to reuse Car's init.
        Then store battery_capacity as an instance attribute (int, in kWh).
        """
        #pass  # YOUR CODE HERE

    def fuel_type(self):
        return "electric"
        """Override: return "electric"."""
        pass  # YOUR CODE HERE

    def start(self):
        return "Electric motor humming silently..."
        """Override: return "Electric motor humming silently..."."""
        pass  # YOUR CODE HERE

    def charge_status(self):
        return f"Battery: {self.battery_capacity}kWh"
        """Return a string in the format: "Battery: 75kWh"."""
        pass  # YOUR CODE HERE


class Bicycle(Vehicle):
    def __init__(self, make, model, year, num_gears):
        super().__init__(make,model,year)
        self.num_gears = num_gears
        """
        Call super().__init__() to reuse Vehicle's init.
        Then store num_gears as an instance attribute.
        """
        #pass  # YOUR CODE HERE

    def fuel_type(self):
        return "human-powered"
        """Override: return "human-powered"."""
        pass  # YOUR CODE HERE

    def start(self):
        return "Pedaling away!"
        """Override: return "Pedaling away!"."""
        pass  # YOUR CODE HERE

    def get_info(self):
        return f"{self.year} {self.make} Bicycle ({self.num_gears} gears)"
        """
        Override: return a string in the format:
            "2022 Trek Bicycle (21 gears)"
        """
        pass  # YOUR CODE HERE
