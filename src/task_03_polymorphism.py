"""
Task 3 — Polymorphism
Concepts: method overriding, duck typing, unified interface,
          no isinstance branching, __str__
"""
from asyncio.constants import SENDFILE_FALLBACK_READBUFFER_SIZE
from email import message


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
        return f"EmailNotification to {self.recipient} (subject: {self.subject})"


class SMSNotification(Notification):
    def send(self):
        """
        If len(message) > 160 → raise ValueError("SMS too long")
        Otherwise return: "SMS to {recipient}: {message}"
        """
        if len(self.message) > 160:
            raise ValueError("SMS too long")
        else:
            return f"SMS to {self.recipient}: {self.message}"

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


