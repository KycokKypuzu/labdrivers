"""Тесты для драйвера AnritsuMS9740A"""

import pytest
from unittest.mock import Mock, patch, call
from src.labdrivers.anritsu import AnritsuMS9740A
from src.labdrivers.anritsu.commands import *
from src.labdrivers.exceptions import InvalidParameterError
from src.labdrivers.models import Spectrum


@pytest.fixture
def anritsu():
    """Фикстура для создания экземпляра драйвера с мокнутым соединением"""
    with patch('src.labdrivers.anritsu.driver.Instrument') as mock_instrument:
        mock_connection = Mock()
        mock_connection.resource.timeout = 30000
        mock_instrument.return_value.connection = mock_connection
        mock_instrument.return_value.query = Mock()
        mock_instrument.return_value.write = Mock()
        driver = AnritsuMS9740A("TCPIP::192.168.1.1::INSTR")
        driver.connection = mock_connection
        driver.query = mock_instrument.return_value.query
        driver.write = mock_instrument.return_value.write
        return driver, mock_instrument.return_value


class TestAnritsuMS9740A:
    """Тесты для драйвера AnritsuMS9740A"""

    def test_initialize(self, anritsu):
        """Проверка инициализации"""
        driver, mock = anritsu
        result = driver.initialize()
        assert result is True
        assert driver.is_spectrum_mode is True
        mock.connection.connect.assert_called_once()

    def test_reset(self, anritsu):
        """Проверка сброса"""
        driver, mock = anritsu
        result = driver.reset()
        assert result is True
        mock.write.assert_called_once_with(RESET)

    def test_set_wl_start(self, anritsu):
        """Проверка установки начальной длины волны"""
        driver, mock = anritsu
        result = driver.set_wl_start(1528.0)
        assert result is True
        mock.write.assert_called_once_with(SET_WL_START(1528.0))

    def test_get_wl_start(self, anritsu):
        """Проверка получения начальной длины волны"""
        driver, mock = anritsu
        mock.query.return_value = "1528.0"
        result = driver.get_wl_start()
        assert result == 1528.0
        mock.query.assert_called_once_with(GET_WL_START)

    def test_set_wl_stop(self, anritsu):
        """Проверка установки конечной длины волны"""
        driver, mock = anritsu
        result = driver.set_wl_stop(1564.0)
        assert result is True
        mock.write.assert_called_once_with(SET_WL_STOP(1564.0))

    def test_get_wl_stop(self, anritsu):
        """Проверка получения конечной длины волны"""
        driver, mock = anritsu
        mock.query.return_value = "1564.0"
        result = driver.get_wl_stop()
        assert result == 1564.0
        mock.query.assert_called_once_with(GET_WL_STOP)

    def test_set_wl_center(self, anritsu):
        """Проверка установки центральной длины волны"""
        driver, mock = anritsu
        result = driver.set_wl_center(1546.0)
        assert result is True
        mock.write.assert_called_once_with(SET_WL_CENTER(1546.0))

    def test_get_wl_center(self, anritsu):
        """Проверка получения центральной длины волны"""
        driver, mock = anritsu
        mock.query.return_value = "1546.0"
        result = driver.get_wl_center()
        assert result == 1546.0
        mock.query.assert_called_once_with(GET_WL_CENTER)

    def test_set_wl_span(self, anritsu):
        """Проверка установки span"""
        driver, mock = anritsu
        result = driver.set_wl_span(36.0)
        assert result is True
        mock.write.assert_called_once_with(SET_WL_SPAN(36.0))

    def test_get_wl_span(self, anritsu):
        """Проверка получения span"""
        driver, mock = anritsu
        mock.query.return_value = "36.0"
        result = driver.get_wl_span()
        assert result == 36.0
        mock.query.assert_called_once_with(GET_WL_SPAN)

    def test_set_obw_valid(self, anritsu):
        """Проверка установки корректного OBW"""
        driver, mock = anritsu
        result = driver.set_obw(0.2)
        assert result is True
        mock.write.assert_called_once_with(SET_OBW(0.2))

    def test_set_obw_invalid(self, anritsu):
        """Проверка установки некорректного OBW"""
        driver, mock = anritsu
        with pytest.raises(InvalidParameterError, match="Invalid OBW: 0.15"):
            driver.set_obw(0.15)

    def test_get_actual_obw(self, anritsu):
        """Проверка получения OBW"""
        driver, mock = anritsu
        mock.query.return_value = "0.2"
        result = driver.get_actual_obw()
        assert result == 0.2
        mock.query.assert_called_once_with(GET_OBW)

    def test_set_vbw_valid(self, anritsu):
        """Проверка установки корректного VBW"""
        driver, mock = anritsu
        result = driver.set_vbw(100)
        assert result is True
        mock.write.assert_called_once_with(SET_VBW(100))

    def test_set_vbw_invalid(self, anritsu):
        """Проверка установки некорректного VBW"""
        driver, mock = anritsu
        with pytest.raises(InvalidParameterError, match="Invalid VBW: 50"):
            driver.set_vbw(50)

    def test_get_vbw(self, anritsu):
        """Проверка получения VBW"""
        driver, mock = anritsu
        mock.query.return_value = "100HZ"
        result = driver.get_vbw()
        assert result == 100
        mock.query.assert_called_once_with(GET_VBW)

    def test_set_sampling_points_valid(self, anritsu):
        """Проверка установки корректного количества точек"""
        driver, mock = anritsu
        result = driver.set_sampling_points(2001)
        assert result is True
        mock.write.assert_called_once_with(SET_POINTS(2001))

    def test_set_sampling_points_invalid(self, anritsu):
        """Проверка установки некорректного количества точек"""
        driver, mock = anritsu
        with pytest.raises(InvalidParameterError, match="Invalid number of points: 1000"):
            driver.set_sampling_points(1000)

    def test_get_sampling_points(self, anritsu):
        """Проверка получения количества точек"""
        driver, mock = anritsu
        mock.query.return_value = "2001"
        result = driver.get_sampling_points()
        assert result == "2001"
        mock.query.assert_called_once_with(GET_POINTS)

    def test_set_ref_level(self, anritsu):
        """Проверка установки опорного уровня"""
        driver, mock = anritsu
        result = driver.set_ref_level(20.0)
        assert result is True
        mock.write.assert_called_once_with(SET_REF_LEVEL(20.0))

    def test_get_ref_level(self, anritsu):
        """Проверка получения опорного уровня"""
        driver, mock = anritsu
        mock.query.return_value = "20.0"
        result = driver.get_ref_level()
        assert result == 20.0
        mock.query.assert_called_once_with(GET_REF_LEVEL)

    def test_single_sweep(self, anritsu):
        """Проверка однократного сканирования"""
        driver, mock = anritsu
        result = driver.single_sweep()
        assert result is True
        mock.query.assert_called_once_with(SINGLE_SWEEP)

    def test_get_power(self, anritsu):
        """Проверка измерения мощности"""
        driver, mock = anritsu
        mock.query.return_value = "-25.5"
        result = driver.get_power(1550.0)
        assert result == -25.5

        call(APPS_OFF)
        call(POWER_WL_SET(1550.0))
        call(POWER_READ)

        assert mock.write.call_count == 2
        mock.query.assert_called_once_with(POWER_READ)

    def test_get_spectrum_without_sweep(self, anritsu):
        """Проверка получения спектра без сканирования"""
        driver, mock = anritsu

        mock.query.side_effect = ["-25.5,-24.8,-23.9"]

        with patch.object(driver, 'get_wl_start', return_value=1528.0):
            with patch.object(driver, 'get_wl_stop', return_value=1530.0):
                result = driver.get_spectrum(single_sweep=False)

        assert isinstance(result, Spectrum)
        assert len(result.wavelengths) == 3
        assert len(result.powers) == 3
        assert result.powers[0] == -25.5
        assert result.wavelengths[0] == 1528.0

    def test_get_spectrum_with_sweep(self, anritsu):
        """Проверка получения спектра со сканированием"""
        driver, mock = anritsu

        mock.query.side_effect = ["-25.5,-24.8,-23.9"]

        with patch.object(driver, 'single_sweep') as mock_sweep:
            with patch.object(driver, 'get_wl_start', return_value=1528.0):
                with patch.object(driver, 'get_wl_stop', return_value=1530.0):
                    result = driver.get_spectrum(single_sweep=True)

        mock_sweep.assert_called_once()
        assert isinstance(result, Spectrum)

    def test_enable_optical_attenuator_on(self, anritsu):
        """Проверка включения аттенюатора"""
        driver, mock = anritsu
        result = driver.enable_optical_attenuator(True)
        assert result is True
        mock.write.assert_called_once_with(ATTENUATOR_ON)

    def test_enable_optical_attenuator_off(self, anritsu):
        """Проверка выключения аттенюатора"""
        driver, mock = anritsu
        result = driver.enable_optical_attenuator(False)
        assert result is True
        mock.write.assert_called_once_with(ATTENUATOR_OFF)

    def test_is_optical_attenuator_enabled_on(self, anritsu):
        """Проверка состояния аттенюатора - включен"""
        driver, mock = anritsu
        mock.query.return_value = "ON"
        result = driver.is_optical_attenuator_enabled()
        assert result is True
        mock.query.assert_called_once_with(ATTENUATOR_STATE)

    def test_is_optical_attenuator_enabled_off(self, anritsu):
        """Проверка состояния аттенюатора - выключен"""
        driver, mock = anritsu
        mock.query.return_value = "OFF"
        result = driver.is_optical_attenuator_enabled()
        assert result is False
        mock.query.assert_called_once_with(ATTENUATOR_STATE)

    def test_set_wavelength_marker_a(self, anritsu):
        """Проверка установки маркера A"""
        driver, mock = anritsu
        result = driver.set_wavelength_marker_A(1550.0)
        assert result is True
        mock.write.assert_called_once_with(SET_MARKER_A(1550.0))

    def test_set_wavelength_marker_b(self, anritsu):
        """Проверка установки маркера B"""
        driver, mock = anritsu
        result = driver.set_wavelength_marker_B(1550.0)
        assert result is True
        mock.write.assert_called_once_with(SET_MARKER_B(1550.0))

    def test_get_wavelength_markers(self, anritsu):
        """Проверка получения маркеров"""
        driver, mock = anritsu
        mock.query.side_effect = ["1550.0", "1555.0"]

        a, b = driver.get_wavelength_markers()
        assert a == 1550.0
        assert b == 1555.0
        assert mock.query.call_count == 2
        mock.query.assert_any_call(GET_MARKER_A)
        mock.query.assert_any_call(GET_MARKER_B)

    def test_peak_search(self, anritsu):
        """Проверка поиска пика"""
        driver, mock = anritsu
        result = driver.peak_search()
        assert result is True
        mock.write.assert_called_once_with(PEAK_SEARCH)

    def test_get_peak(self, anritsu):
        """Проверка получения пика"""
        driver, mock = anritsu
        mock.query.return_value = "1550.123,-25.5DBM"
        wavelength, power = driver.get_peak()
        assert wavelength == 1550.123
        assert power == -25.5
        mock.query.assert_called_once_with(GET_ALL_MARKERS)