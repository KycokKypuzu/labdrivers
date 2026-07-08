"""Библиотека Device Drivers для взаимодействия с приборами оптических измерений"""

from .instrument import Instrument
from .connection import VisaConnection


__version__ = "0.1.0"

__all__ = ["Instrument", "VisaConnection"]