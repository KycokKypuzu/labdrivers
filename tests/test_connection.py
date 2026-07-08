"""Тесты для модуля connection.py"""

import pytest
from unittest.mock import Mock, patch
from src.labdrivers.connection import VisaConnection
from src.labdrivers.exceptions import VisaError


class TestVisaConnection:
    """Тесты для VisaConnection"""

    def test_init(self):
        """Проверка инициализации"""
        conn = VisaConnection("TCPIP::192.168.1.1::INSTR", timeout=5000)
        assert conn.resource_name == "TCPIP::192.168.1.1::INSTR"
        assert conn.timeout == 5000
        assert conn.resource is None
        assert conn.connected is False

    def test_connect_success(self):
        """Проверка успешного подключения"""
        with patch.object(VisaConnection, '_resource_manager') as mock_rm:
            mock_resource = Mock()
            mock_rm.open_resource.return_value = mock_resource
            conn = VisaConnection("TCPIP::192.168.1.1::INSTR", timeout=5000)
            conn.connect()
            assert conn.connected is True
            mock_rm.open_resource.assert_called_once_with("TCPIP::192.168.1.1::INSTR")
            assert mock_resource.timeout == 5000

    def test_connect_failure(self):
        """Проверка ошибки подключения"""
        with patch.object(VisaConnection, '_resource_manager') as mock_rm:
            mock_rm.open_resource.side_effect = Exception("Connection failed")
            conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
            with pytest.raises(VisaError, match="Cannot connect to TCPIP::192.168.1.1::INSTR"):
                conn.connect()

    def test_disconnect(self):
        """Проверка отключения"""
        with patch.object(VisaConnection, '_resource_manager') as mock_rm:
            mock_resource = Mock()
            mock_rm.open_resource.return_value = mock_resource
            conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
            conn.connect()
            conn.disconnect()
            assert conn.connected is False
            mock_resource.close.assert_called_once()

    def test_write_success(self):
        """Проверка успешной записи"""
        with patch.object(VisaConnection, '_resource_manager') as mock_rm:
            mock_resource = Mock()
            mock_rm.open_resource.return_value = mock_resource
            conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
            conn.connect()
            conn.write("*RST")
            mock_resource.write.assert_called_once_with("*RST")

    def test_write_failure_not_connected(self):
        """Проверка ошибки записи при отсутствии подключения"""
        conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
        with pytest.raises(VisaError, match="Device is not connected"):
            conn.write("*RST")

    def test_query_success(self):
        """Проверка успешного запроса"""
        with patch.object(VisaConnection, '_resource_manager') as mock_rm:
            mock_resource = Mock()
            mock_resource.query.return_value = "Anritsu,MS9740A,123456,1.0"
            mock_rm.open_resource.return_value = mock_resource
            conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
            conn.connect()
            result = conn.query("*IDN?")
            assert result == "Anritsu,MS9740A,123456,1.0"
            mock_resource.query.assert_called_once_with("*IDN?", delay=0)

    def test_query_with_delay(self):
        """Проверка запроса с задержкой"""
        with patch.object(VisaConnection, '_resource_manager') as mock_rm:
            mock_resource = Mock()
            mock_resource.query.return_value = "OK"
            mock_rm.open_resource.return_value = mock_resource
            conn = VisaConnection("TCPIP::192.168.1.1::INSTR", query_delay=0.5)
            conn.connect()
            result = conn.query("*IDN?")
            assert result == "OK"
            mock_resource.query.assert_called_once_with("*IDN?", delay=0.5)

    def test_read_success(self):
        """Проверка успешного чтения"""
        with patch.object(VisaConnection, '_resource_manager') as mock_rm:
            mock_resource = Mock()
            mock_resource.read.return_value = "Response data"
            mock_rm.open_resource.return_value = mock_resource
            conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
            conn.connect()
            result = conn.read()
            assert result == "Response data"
            mock_resource.read.assert_called_once()

    def test_query_failure_not_connected(self):
        """Проверка ошибки запроса при отсутствии подключения"""
        conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
        with pytest.raises(VisaError, match="Device is not connected"):
            conn.query("*IDN?")

    def test_read_failure_not_connected(self):
        """Проверка ошибки чтения при отсутствии подключения"""
        conn = VisaConnection("TCPIP::192.168.1.1::INSTR")
        with pytest.raises(VisaError, match="Device is not connected"):
            conn.read()