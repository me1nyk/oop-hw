"""
Task 4 — Abstraction
Concepts: ABC, @abstractmethod, enforced contracts, @property,
          combined with encapsulation and polymorphism
"""

from abc import ABC, abstractmethod
from pdb import post_mortem
from unittest import registerResult


class DatabaseConnector(ABC):
    def __init__(self, host, port):
        """
        Store host and port as instance attributes.
        Also set self._connected = False (tracks connection state).
        """
        self.host = host
        self.port = port
        self._connected = False

    @property
    def is_connected(self):
        """Read-only property — return self._connected. No setter needed."""
        return self._connected

    @abstractmethod
    def connect(self):
        """
        Abstract — must be implemented by every subclass.
        Should set _connected = True and return True.
        """
        pass

    @abstractmethod
    def disconnect(self):
        """
        Abstract — must be implemented by every subclass.
        Should set _connected = False.
        """
        pass

    @abstractmethod
    def execute(self, query):
        """
        Abstract — must be implemented by every subclass.
        Should execute the query and return a list of results.
        """
        pass

    def run_query(self, query):
        """
        Concrete method — do NOT override this in subclasses.
        Steps:
          1. If not connected → raise ConnectionError("Not connected")
          2. Call self.execute(query) and return its result.
        """
        if not self._connected:
            raise ConnectionError("Not connected")
        return self.execute(query)


class MockSQLDatabase(DatabaseConnector):
    def __init__(self, host, port):
        """
        Call super().__init__() to set host, port, _connected.
        Also define the in-memory data store:
            self._data = {"users": ["alice", "bob"], "products": ["laptop", "phone"]}
        """
        super().__init__(host, port)
        self._data = {"users": ["alice", "bob"], "products": ["laptop", "phone"]}
    def connect(self):
        """Set _connected = True and return True."""
        self._connected = True
        return self._connected

    def disconnect(self):
        """Set _connected = False."""
        self._connected = False
        return self._connected

    def execute(self, query):
        """
        Parse and run the query against self._data:
          - If query starts with "SELECT * FROM ":
              extract the table name (everything after "SELECT * FROM ")
              return self._data.get(table_name, [])
          - Otherwise → raise ValueError(f"Unsupported query: {query}")
        """
        if not query.startswith("SELECT * FROM "):
            raise ValueError(f"Unsupported query: {query}")
        else:
            s = len("SELECT * FROM ")
            table_name = query[s:]
            return self._data.get(table_name, [])
class MockCSVDatabase(DatabaseConnector):
    def __init__(self, host, port, filename):
        """
        Call super().__init__() to set host, port, _connected.
        Then store filename as an instance attribute.
        """
        super().__init__(host, port)
        self.filename = filename

    def connect(self):
        """Set _connected = True and return True."""
        self._connected = True
        return self._connected

    def disconnect(self):
        """Set _connected = False."""
        self._connected = False
        return self._connected

    def execute(self, query):
        """
        Ignore the query — simulate reading a CSV file.
        Return: [f"row1_from_{self.filename}", f"row2_from_{self.filename}"]
        """
        return [f"row1_from_{self.filename}", f"row2_from_{self.filename}"]



def fetch_data(connector, query):
    """
    A standalone function that works with ANY DatabaseConnector subclass.
    Steps:
      1. Call connector.connect()
      2. Call connector.run_query(query) and store the result
      3. Call connector.disconnect()
      4. Return the result

    IMPORTANT: do NOT use isinstance() — this must work polymorphically.
    """
    connector.connect()
    result =  connector.run_query(query)
    connector.disconnect()
    return result

