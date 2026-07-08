"""Набор исключений"""


class DriverError(Exception):
    """Базовое исключение"""


class ConnectionError(DriverError):
    """Ошибка подключения"""


class VisaError(ConnectionError):
    """Ошибка работы модуля Pyvisa"""


class CommandError(DriverError):
    """Ошибка отправки команды"""


class MeasurementError(DriverError):
    """Ошибка измерения"""


class InvalidParameterError(DriverError):
    """Некорректный параметр"""