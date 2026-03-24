"""
Task 4 — Abstraction
Concepts: ABC, @abstractmethod, enforced contracts, @property,
          combined with encapsulation and polymorphism
"""

from abc import ABC, abstractmethod
from os import name


class DatabaseConnector(ABC):
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self._connected = False
        """
        Store host and port as instance attributes.
        Also set self._connected = False (tracks connection state).
        """
        #pass  # YOUR CODE HERE

    @property
    def is_connected(self):
        return self._connected
        """Read-only property — return self._connected. No setter needed."""
        pass  # YOUR CODE HERE

    @abstractmethod
    def connect(self):
        self._connected = True
        return True

        """
        Abstract — must be implemented by every subclass.
        Should set _connected = True and return True.
        """
        pass  # YOUR CODE HERE

    @abstractmethod
    def disconnect(self):
        self._connected = False

        """
        Abstract — must be implemented by every subclass.
        Should set _connected = False.
        """
        #pass  # YOUR CODE HERE

    @abstractmethod
    def execute(self, query):
        return [{query}]

        """
        Abstract — must be implemented by every subclass.
        Should execute the query and return a list of results.
        """
        pass  # YOUR CODE HERE

    def run_query(self, query):
        if not self._connected:
            raise ConnectionError("Not connected")
        self.execute(query)
        return self.execute(query)
        """
        Concrete method — do NOT override this in subclasses.
        Steps:
          1. If not connected → raise ConnectionError("Not connected")
          2. Call self.execute(query) and return its result.
        """
        pass  # YOUR CODE HERE


class MockSQLDatabase(DatabaseConnector):
    def __init__(self, host, port):
        super().__init__(host, port)
        self.data = {
            "users": ["alice", "bob"],
            "products": ["laptop", "phone"]
        }

        """
        Call super().__init__() to set host, port, _connected.
        Also define the in-memory data store:
            self._data = {"users": ["alice", "bob"], "products": ["laptop", "phone"]}
        """
       # pass  # YOUR CODE HERE

    def connect(self):
        self._connected = True
        return True
        """Set _connected = True and return True."""
        pass  # YOUR CODE HERE

    def disconnect(self):
        self._connected = False

        """Set _connected = False."""
       # pass  # YOUR CODE HERE

    def execute(self, query):
        if query.startswith("SELECT * FROM"):
            table_name = query[len("SELECT * FROM "):].strip()
            return self.data.get(table_name, [])
        else:
            raise ValueError(f"Unsupported query: {query}")
        """
        Parse and run the query against self._data:
          - If query starts with "SELECT * FROM ":
              extract the table name (everything after "SELECT * FROM ")
              return self._data.get(table_name, [])
          - Otherwise → raise ValueError(f"Unsupported query: {query}")
        """
        pass  # YOUR CODE HERE


class MockCSVDatabase(DatabaseConnector):
    def __init__(self, host, port, filename):
        super().__init__(host,port)
        self.filename = filename
        """
        Call super().__init__() to set host, port, _connected.
        Then store filename as an instance attribute.
        """
        #pass  # YOUR CODE HERE

    def connect(self):
        self._connected = True
        return True
        """Set _connected = True and return True."""
        pass  # YOUR CODE HERE

    def disconnect(self):
        self._connected = False
        """Set _connected = False."""
        pass  # YOUR CODE HERE

    def execute(self, query):
        return [f"row1_from_{self.filename}",f"row2_from_{self.filename}"]
        """
        Ignore the query — simulate reading a CSV file.
        Return: [f"row1_from_{self.filename}", f"row2_from_{self.filename}"]
        """
        pass  # YOUR CODE HERE


def fetch_data(connector, query):
    connector.connect()
    result = connector.run_query(query)
    connector.disconnect()
    return result
    """
    A standalone function that works with ANY DatabaseConnector subclass.
    Steps:
      1. Call connector.connect()
      2. Call connector.run_query(query) and store the result
      3. Call connector.disconnect()
      4. Return the result

    IMPORTANT: do NOT use isinstance() — this must work polymorphically.
    """
    pass  # YOUR CODE HERE
