"""Драйвер для спектроанализатора AnritsuMS9740A"""


import time

from .commands import SET_WL_START, GET_WL_START, SET_WL_STOP, GET_WL_STOP, SET_WL_CENTER, \
    GET_WL_CENTER, SET_WL_SPAN, GET_WL_SPAN, SET_OBW, GET_OBW, SET_VBW, GET_VBW, SET_POINTS, GET_POINTS, SET_REF_LEVEL, \
    GET_REF_LEVEL, RESET, SINGLE_SWEEP, POWER_READ, TRACE_DATA, ATTENUATOR_ON, ATTENUATOR_OFF, ATTENUATOR_STATE, \
    SET_MARKER_A, SET_MARKER_B, GET_MARKER_A, GET_MARKER_B, PEAK_SEARCH, WAIT, GET_ALL_MARKERS, APPS_OFF, POWER_WL_SET
from ..instrument import Instrument
from ..models import Spectrum
from ..exceptions import InvalidParameterError


class AnritsuMS9740A(Instrument):
    """Класс драйвера AnritsuMS9740A

    Поддерживаемые функции:
        - настройка длин волн
        - настройка OBW/VBW
        - сканирование спектра
        - измерение мощности
        - spectrum acquisition
        - markers
        - peak search
        - WDM analysis
    """

    VALID_OBW = [0.03, 0.05, 0.07, 0.1, 0.2, 0.5, 1.0]  # допустимое оптическое разрешение
    VALID_POINTS = [51, 101, 251, 501, 1001, 2001, 5001, 10001, 20001, 50001]  # допустимое количество точек
    VALID_VBW = [10, 100, 200, 1000, 2000, 10000, 100000, 1000000] # допустимое видео разрешение

    def __init__(self, connection_string: str):
        super().__init__(connection_string)
        self.is_spectrum_mode = False

    def initialize(self):
        self.connect()
        self.is_spectrum_mode = True
        return True

    def reset(self):
        self.write(RESET)
        time.sleep(1)
        return True

    #  Wavelength

    def set_wl_start(self, wavelength: float):
        self.write(SET_WL_START(wavelength))
        return True

    def get_wl_start(self) -> float:
        return float(self.query(GET_WL_START))

    def set_wl_stop(self, wavelength: float):
        self.write(SET_WL_STOP(wavelength))
        return True

    def get_wl_stop(self) -> float:
        return float(self.query(GET_WL_STOP))

    def set_wl_center(self, wavelength: float):
        self.write(SET_WL_CENTER(wavelength))
        return True

    def get_wl_center(self):
        return float(self.query(GET_WL_CENTER))

    def set_wl_span(self, span: float):
        self.write(SET_WL_SPAN(span))
        return True

    def get_wl_span(self):
        return float(self.query(GET_WL_SPAN))

    #  Resolution

    def set_obw(self, resolution: float):
        if resolution not in self.VALID_OBW:
            raise InvalidParameterError(f"Invalid OBW: {resolution}")
        self.write(SET_OBW(resolution))
        return True

    def get_actual_obw(self):
        return float(self.query(GET_OBW))

    def set_vbw(self, vbw: int):
        if vbw not in self.VALID_VBW:
            raise InvalidParameterError(f"Invalid VBW: {vbw}")
        self.write(SET_VBW(vbw))
        return True

    def get_vbw(self):
        return int(self.query(GET_VBW).replace('HZ', ''))

    #  Sampling

    def set_sampling_points(self, points: int):
        if points not in self.VALID_POINTS:
            raise InvalidParameterError(f"Invalid number of points: {points}")
        self.write(SET_POINTS(points))
        return True

    def get_sampling_points(self):
        return self.query(GET_POINTS)

    #  Reference level

    def set_ref_level(self, level: float):
        self.write(SET_REF_LEVEL(level))
        return True

    def get_ref_level(self):
        return float(self.query(GET_REF_LEVEL))

    #  Sweep

    def single_sweep(self):
        self.connection.resource.timeout = 120000
        self.query(SINGLE_SWEEP)
        self.connection.resource.timeout = 30000
        return True

    #  Power measurement

    def get_power(self, wl: float=1550) -> float:
        self.write(APPS_OFF)
        self.write(POWER_WL_SET(wl))
        time.sleep(5)
        value = self.query(POWER_READ)
        return float(value)

    #  Spectrum

    def get_spectrum(self, single_sweep: bool = False) -> Spectrum:
        if single_sweep:
            self.single_sweep()
        raw = self.query(TRACE_DATA)
        powers = [float(x) for x in raw.split(",") if x]
        start = self.get_wl_start()
        stop = self.get_wl_stop()
        step = (stop - start) / (len(powers) - 1)
        wavelengths = [start + i * step for i in range(len(powers))]
        return Spectrum(wavelengths=wavelengths, powers=powers)

    #  Optical attenuator

    def enable_optical_attenuator(self, enabled: bool):
        if enabled:
            self.write(ATTENUATOR_ON)
        else:
            self.write(ATTENUATOR_OFF)
        return True

    def is_optical_attenuator_enabled(self):
        response = self.query(ATTENUATOR_STATE)
        return response.strip() in ("1", "ON")

    # Markers

    def set_wavelength_marker_A(self, wavelength: float):
        self.write(SET_MARKER_A(wavelength))
        return True

    def set_wavelength_marker_B(self, wavelength: float):
        self.write(SET_MARKER_B(wavelength))
        return True

    def get_wavelength_markers(self):
        a = float(self.query(GET_MARKER_A))
        b = float(self.query(GET_MARKER_B))
        return a, b

    #  Peak
    def peak_search(self):
        self.write(PEAK_SEARCH)
        return True

    def get_peak(self):
        wl, pwr = self.query(GET_ALL_MARKERS).strip().split(',')
        return float(wl), float(pwr.replace('DBM', ''))
