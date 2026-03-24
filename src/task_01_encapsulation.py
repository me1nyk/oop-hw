"""
Task 1 — Encapsulation
Concepts: public/protected/private attributes, @property with validation,
          name mangling, dunder methods (__str__, __repr__)
"""


class UserProfile:
    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.__password = password
        self._login_count = 0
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
        if len(username) < 3:
            raise ValueError("Username too short")
        if len(password) < 6:
            raise ValueError("Password too short")
        #pass  # YOUR CODE HERE

    @property
    def email(self):
        return self._email
        """Return the protected _email attribute."""
        pass  # YOUR CODE HERE

    @email.setter
    def email(self, value):
        if  "@" not in value or "." not in value:
            raise ValueError("Invalid email")

        self._email = value

        """
        Validate that '@' is present in value.
        If not → raise ValueError("Invalid email")
        Then store in _email.
        """
        #pass  # YOUR CODE HERE

    @property
    def login_count(self):
        return self._login_count
        """Return _login_count. No setter — this property must be read-only."""
        pass  # YOUR CODE HERE

    def login(self, password):
        if self.__password == password:
            self._login_count += 1
            return True
        else:
            return False
        """
        Compare password against the private __password.
        - Match    → increment _login_count by 1, return True
        - No match → return False (do NOT increment)
        """
        pass  # YOUR CODE HERE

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
        if len(new_password) < 6:
            raise ValueError("Password too short")
        self.__password = new_password
        #pass  # YOUR CODE HERE

    def __str__(self):
        return  f"UserProfile(username={self.username}, email={self.email})"
        """
        Return a human-readable string in this exact format:
            "UserProfile(username=alice, email=alice@example.com)"
        (no quotes around the values)
        """
        pass  # YOUR CODE HERE

    def __repr__(self):
        return f"UserProfile(username='{self.username}', email='{self.email}', logins={self._login_count})"
        """
        Return an unambiguous string in this exact format:
            "UserProfile(username='alice', email='alice@example.com', logins=3)"
        (single quotes around string values, integer for logins)
        """
        pass  # YOUR CODE HERE
