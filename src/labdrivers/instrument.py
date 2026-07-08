"""
Base instrument class.
"""

from __future__ import annotations

from .connection import VisaConnection


class Instrument:
    """Родительский класс для всех драйверов на pyvisa"""

    def __init__(self, connection_string: str):
        self.connection = VisaConnection(connection_string)

    def connect(self):
        self.connection.connect()

    def disconnect(self):
        self.connection.disconnect()

    def write(self, command: str):
        self.connection.write(command)

    def query(self, command: str):
        return self.connection.query(command)

    def identify(self):
        return self.query("*IDN?")