"""
Task 1 — Encapsulation
Concepts: public/protected/private attributes, @property with validation,
          name mangling, dunder methods (__str__, __repr__)
"""


class UserProfile:
    def __init__(self, username: str, email: str, password: int) -> None:
        """
        Store the following attributes:
          - username  → public attribute (str)
          - _email    → protected attribute (str), set via the email setter so validation runs
          - __password → private attribute (str), stored as-is (no hashing needed)
          - _login_count → protected attribute (int), starts at 0

        Validation (raise ValueError with exact message):
          - len(username) < 3  → raise ValueError("Username too short")
          - len(password) < 6  → raise ValueError("Password too short")
        """
        self.username = username
        self._email = email
        self.__password = password
        self._login_count = 0
        if len(username) < 3: raise ValueError("Username too short")
        if len(password) < 6: raise ValueError("Password too short")


    @property
    def email(self) -> str:
        """Return the protected _email attribute."""
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        """
        Validate that '@' is present in value.
        If not → raise ValueError("Invalid email")
        Then store in _email.
        """
        if "@" not in value: raise ValueError("Invalid email")
        self._email = value


    @property
    def login_count(self):
        """Return _login_count. No setter — this property must be read-only."""
        return self._login_count

    def login(self, password: int) -> bool:
        """
        Compare password against the private __password.
        - Match    → increment _login_count by 1, return True
        - No match → return False (do NOT increment)
        """
        if password == self.__password:
            self._login_count += 1
            return True
        return False

    def change_password(self, old_password, new_password):
        """
        Change the stored password.
        Steps:
          1. Verify old_password by calling self.login(old_password).
             If it returns False → raise ValueError("Wrong password")
          2. Validate len(new_password) >= 6.
             If too short → raise ValueError("Password too short")
          3. Store new_password in __password.

        Note: self.login() increments _login_count on success — that is expected.
        """
        if not self.login(old_password):
            raise ValueError("Wrong password")
        if len(new_password) < 6: # ok ?
            raise ValueError("Password too short")
        self.__password = new_password


    def __str__(self):
        """
        Return a human-readable string in this exact format:
            "UserProfile(username=alice, email=alice@example.com)"
        (no quotes around the values)
        """
        return f"UserProfile(username={self.username}, email={self._email})"

    def __repr__(self):
        """
        Return an unambiguous string in this exact format:
            "UserProfile(username='alice', email='alice@example.com', logins=3)"
        (single quotes around string values, integer for logins)
        """
        return  (f"UserProfile(username=\'{self.username}\',"
                 f" email=\'{self._email}\', logins={self._login_count})")
