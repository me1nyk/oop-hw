class Notification:
    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message

    def send(self):
        raise NotImplementedError("Subclasses must implement send()")

    def get_preview(self):
        if len(self.message) <= 20:
            return self.message
        return self.message[:20] + "..."

    def __str__(self):
        return f"Notification to {self.recipient}"


class EmailNotification(Notification):
    def __init__(self, recipient, message, subject):
        super().__init__(recipient, message)
        self.subject = subject

    def send(self):
        return f"Email to {self.recipient}: [{self.subject}] {self.message}"

    def __str__(self):
        return f"EmailNotification to {self.recipient} (subject: {self.subject})"


class SMSNotification(Notification):
    def send(self):
        if len(self.message) > 160:
            raise ValueError("SMS too long")
        return f"SMS to {self.recipient}: {self.message}"

    def __str__(self):
        return f"SMSNotification to {self.recipient}"


class PushNotification(Notification):
    def __init__(self, recipient, message, app_name):
        super().__init__(recipient, message)
        self.app_name = app_name

    def send(self):
        return f"[{self.app_name}] Push to {self.recipient}: {self.message}"

    def __str__(self):
        return f"PushNotification from {self.app_name} to {self.recipient}"


def send_all(notifications):
    results = []
    for n in notifications:
        results.append(n.send())
    return results