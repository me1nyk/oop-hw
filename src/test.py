from pyexpat.errors import messages


class Vehicle:
    total_vehicles = 0  # class attribute — shared across ALL Vehicle instances and subclasses

    def __init__(self, make, model, year):
        """
        Store make, model, year as instance attributes.
        Also increment the class attribute total_vehicles by 1.
        """
        self.make = make
        self.model = model
        self.year = year
        self.total_vehicles = Vehicle.total_vehicles + 1

    def get_info(self):
        """Return a string in the format: "2020 Toyota Camry"  (year make model)"""
        return f"{self.year} {self.make} {self.model}"

    def fuel_type(self):
        """Return the string "unknown"."""
        return "unknown"

    def start(self):
        """Return the string "Vehicle starting..."."""
        return "Vehicle starting..."

    @classmethod
    def get_total(cls):
        """Return the current value of total_vehicles."""
        return cls.total_vehicles

    def __str__(self):
        """Return the same string as get_info()."""
        return f"{self.year, self.make, self.model}"


class Car(Vehicle):
    def __init__(self, make, model, year, num_doors=4):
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
        return "Car engine roaring..."

    def honk(self):
        """Return "Beep beep!"."""
        return "Beep beep!"


class ElectricCar(Car):
    def __init__(self, make, model, year, battery_capacity, num_doors=4):
        """
        Call super().__init__() to reuse Car's init.
        Then store battery_capacity as an instance attribute (int, in kWh).
        """
        super().__init__(make, model, year)
        self.battery_capacity = battery_capacity
        self.num_doors = num_doors

    def fuel_type(self):
        """Override: return "electric"."""
        return "electric"

    def start(self):
        """Override: return "Electric motor humming silently..."."""
        return "Electric motor humming..."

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
        return f"{self.year} {self.make} Bicycle ({self.num_gears} gears)"
c = Car("Toyota", "Camry", 2020)
print(c.get_info())

messages = "jrjfjiwniindiojwnjuiiioijhuiujnvf"
print(messages[:20])

class Notification:
    def __init__(self, recipient, message):
        """Store recipient and message as instance attributes."""
        self.recipient = recipient
        self.message = message


    def send(self):
        """
        Base implementation — subclasses MUST override this.
        Raise NotImplementedError("Subclasses must implement send()")
        """
        raise NotImplementedError("Subclasses must implement send()")

    def get_preview(self):
        """
        Return a preview of the message:
          - If len(message) <= 20 → return the full message
          - If len(message) >  20 → return the first 20 characters + "..."
        Example: "This is a very long ..."
        """
        if len(self.message) <= 20:
            return self.message
        else:
            return self.message[:20] + "..."

    def __str__(self):
        """Return "Notification to {recipient}"."""
        return f"Notification to {self.recipient}"


class EmailNotification(Notification):
    def __init__(self, recipient, message, subject):
        """
        Call super().__init__() to store recipient and message.
        Then store subject as an instance attribute.
        """
        super().__init__(recipient, message)
        self.subject = subject

    def send(self):
        """
        Return a string in the format:
            "Email to {recipient}: [{subject}] {message}"
        """
        return f"Email to {self.recipient}: [{self.subject}] {self.message}"

    def __str__(self):
        """Return "EmailNotification to {recipient} (subject: {subject})"."""
        return f"Email to {self.recipient} (subject :  {self.subject})"


class SMSNotification(Notification):
    def send(self):
        """
        If len(message) > 160 → raise ValueError("SMS too long")
        Otherwise return: "SMS to {recipient}: {message}"
        """
        if len(self.message) > 160:
            raise ValueError("SMS too long")
        else:
            return f"SMS to {self.recipient} : {self.message}"

    def __str__(self):
        """Return "SMSNotification to {recipient}"."""
        return f"SMSNotification to {self.recipient}"


class PushNotification(Notification):
    def __init__(self, recipient, message, app_name):
        """
        Call super().__init__() to store recipient and message.
        Then store app_name as an instance attribute.
        """
        super().__init__(recipient, message)
        self.app_name = app_name

    def send(self):
        """
        Return a string in the format:
            "[{app_name}] Push to {recipient}: {message}"
        """
        return f"[{self.app_name}] Push to {self.recipient}: {self.message}"

    def __str__(self):
        """Return "PushNotification from {app_name} to {recipient}"."""
        return f"PushNotification from {self.app_name} to {self.recipient}"


def send_all(notifications):
    """
    Accept a list of any objects that have a .send() method.
    Call .send() on each object and return a list of all results.

    IMPORTANT: do NOT use isinstance() — rely purely on duck typing.

    Example:
        send_all([sms, email, push]) → ["SMS to ...", "Email to ...", "[App] Push to ..."]
    """
    SEND= []
    for notification in notifications:
        SEND.append(notification.send())
    return SEND
n = SMSNotification("555-1234", "Hello!")
print(n.send())
