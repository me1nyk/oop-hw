"""
Task 3 — Polymorphism
Concepts: method overriding, duck typing, unified interface,
          no isinstance branching, __str__
"""
from email import message


class Notification:
    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message
        """Store recipient and message as instance attributes."""
        #pass  # YOUR CODE HERE

    def send(self):
        raise NotImplementedError("Subclasses must implement send()")
        """
        Base implementation — subclasses MUST override this.
        Raise NotImplementedError("Subclasses must implement send()")
        """
        pass  # YOUR CODE HERE

    def get_preview(self):
        if len(self.message) <= 20:
            return self.message
        if len(self.message) > 20:
            return self.message[:20] + "..."
        """
        Return a preview of the message:
          - If len(message) <= 20 → return the full message
          - If len(message) >  20 → return the first 20 characters + "..."
        Example: "This is a very long ..."
        """
       # pass  # YOUR CODE HERE

    def __str__(self):
        return f"Notification from {self.recipient} "
        """Return "Notification to {recipient}"."""
        pass  # YOUR CODE HERE


class EmailNotification(Notification):
    def __init__(self, recipient, message, subject):
        super().__init__(recipient, message)
        self.subject = subject
        """
        Call super().__init__() to store recipient and message.
        Then store subject as an instance attribute.
        """
       # pass  # YOUR CODE HERE

    def send(self):
        return f"Email to {self.recipient}: [{self.subject}] {self.message}"
        """
        Return a string in the format:
            "Email to {recipient}: [{subject}] {message}"
        """
        pass  # YOUR CODE HERE

    def __str__(self):
        return f"EmailNotification to {self.recipient} (subject: {self.subject})"
        """Return "EmailNotification to {recipient} (subject: {subject})"."""
        pass  # YOUR CODE HERE


class SMSNotification(Notification):
    def send(self):
        if len(self.message) > 160:
            raise ValueError("SMS too long")
        return f"SMS to {self.recipient}: {self.message}"
        """
        If len(message) > 160 → raise ValueError("SMS too long")
        Otherwise return: "SMS to {recipient}: {message}"
        """
        pass  # YOUR CODE HERE

    def __str__(self):
        return f"SMSNotification to {self.recipient}"
        """Return "SMSNotification to {recipient}"."""
        pass  # YOUR CODE HERE


class PushNotification(Notification):
    def __init__(self, recipient, message, app_name):
        super().__init__(recipient, message)
        self.app_name = app_name
        """
        Call super().__init__() to store recipient and message.
        Then store app_name as an instance attribute.
        """
        #pass  # YOUR CODE HERE

    def send(self):
        return f"[{self.app_name}] Push to {self.recipient}: {self.message}"
        """
        Return a string in the format:
            "[{app_name}] Push to {recipient}: {message}"
        """
        pass  # YOUR CODE HERE

    def __str__(self):
        return f"PushNotification from {self.app_name} to {self.recipient}"
        """Return "PushNotification from {app_name} to {recipient}"."""
        pass  # YOUR CODE HERE


def send_all(notifications):
    result = []
    for n in notifications:
        result.append(n.send())
    return result
    """
    Accept a list of any objects that have a .send() method.
    Call .send() on each object and return a list of all results.

    IMPORTANT: do NOT use isinstance() — rely purely on duck typing.

    Example:
        send_all([sms, email, push]) → ["SMS to ...", "Email to ...", "[App] Push to ..."]
    """
    pass  # YOUR CODE HERE
