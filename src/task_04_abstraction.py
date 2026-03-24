from abc import ABC, abstractmethod

class DatabaseConnector(ABC):
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self._connected = False

    @property
    def is_connected(self):
        return self._connected

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def execute(self, query):
        pass

    def run_query(self, query):
        if not self.is_connected:
            raise ConnectionError("Not connected")
        return self.execute(query)


class MockSQLDatabase(DatabaseConnector):
    def __init__(self, host, port):
        super().__init__(host, port)
        self._data = {"users": ["alice", "bob"], "products": ["laptop", "phone"]}

    def connect(self):
        self._connected = True
        return True

    def disconnect(self):
        self._connected = False

    def execute(self, query):
        prefix = "SELECT * FROM "
        if query.startswith(prefix):
            table_name = query[len(prefix):]
            return self._data.get(table_name, [])
        else:
            raise ValueError(f"Unsupported query: {query}")


class MockCSVDatabase(DatabaseConnector):
    def __init__(self, host, port, filename):
        super().__init__(host, port)
        self.filename = filename

    def connect(self):
        self._connected = True
        return True

    def disconnect(self):
        self._connected = False

    def execute(self, query):
        return [f"row1_from_{self.filename}", f"row2_from_{self.filename}"]


def fetch_data(connector, query):
    connector.connect()
    try:
        result = connector.run_query(query)
    finally:
        connector.disconnect()
    return result