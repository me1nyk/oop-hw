class UserProfile:
    def __init__(self, username, email, password):
        if len(username) < 3:
            raise ValueError("Username too short")
        if len(password) < 6:
            raise ValueError("Password too short")

        self.username = username
        self.email = email
        self.__password = password
        self._login_count = 0


    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email")
        self._email = value


    @property
    def login_count(self):
        return self._login_count


    def login(self, password):
        if password == self.__password:
            self._login_count += 1
            return True
        return False


    def change_password(self, old_password, new_password):
        if not self.login(old_password):
            raise ValueError("Wrong password")
        if len(new_password) < 6:
            raise ValueError("Password too short")
        self.__password = new_password


    def __str__(self):
        return f"UserProfile(username={self.username}, email={self._email})"


    def __repr__(self):
        return f"UserProfile(username='{self.username}', email='{self.email}', logins={self.login_count})"