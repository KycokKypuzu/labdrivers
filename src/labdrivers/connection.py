"""Обёртка над Pyvisa для подключения к прибору"""

from __future__ import annotations
import pyvisa
from .exceptions import VisaError


class VisaConnection:
    """Обёртка над pyvisa

    Поддерживает: TCP/IP, GPIB, Serial"""

    _resource_manager = None


    def __init__(self, resource_name: str, read_termination: str | None = None, write_termination: str | None = None,
                 query_delay: float = 0, timeout: int = 30000):  # Добавил timeout
        self.resource_name = resource_name
        self.read_termination = read_termination
        self.write_termination = write_termination
        self.query_delay = query_delay
        self.timeout = timeout  # Сохраняем таймаут
        self.resource = None
        if self.__class__._resource_manager is None:
            self.__class__._resource_manager = (pyvisa.ResourceManager())

    @property
    def connected(self) -> bool:
        return self.resource is not None

    def connect(self):
        if self.connected:
            return
        try:
            self.resource = (self._resource_manager.open_resource(self.resource_name))
            if self.read_termination:
                self.resource.read_termination = self.read_termination
            if self.write_termination:
                self.resource.write_termination = self.write_termination
            self.resource.timeout = self.timeout
        except Exception as exc:
            raise VisaError(f"Cannot connect to {self.resource_name}") from exc

    def disconnect(self):
        if self.resource:
            self.resource.close()
        self.resource = None

    def write(self, command: str):
        if not self.connected:
            raise VisaError("Device is not connected")
        self.resource.write(command)

    def read(self) -> str:
        if not self.connected:
            raise VisaError("Device is not connected")
        return self.resource.read()

    def query(self, command: str) -> str:
        if not self.connected:
            raise VisaError("Device is not connected")
        return self.resource.query(command, delay=self.query_delay).strip()