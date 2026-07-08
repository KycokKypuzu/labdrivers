"""Модели, используемые в классах устройств"""

from dataclasses import dataclass


@dataclass
class Spectrum:
    """Результат измерения спектра"""
    wavelengths: list[float]
    powers: list[float]
