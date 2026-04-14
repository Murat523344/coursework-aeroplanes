"""Тесты для API клиента."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from unittest.mock import patch, MagicMock
from requests.exceptions import RequestException
from api_client import APIClient


class TestAPIClient:
    """Тесты для APIClient."""

    def test_init(self):
        """Тест инициализации."""
        client = APIClient()
        assert client._base_url == "https://opensky-network.org/api/states/all"

    @patch('api_client.requests.get')
    def test_check_connection_success(self, mock_get):
        """Тест успешного подключения."""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        client = APIClient()
        result = client._check_connection()

        assert result is True
        mock_get.assert_called_once()

    @patch('api_client.requests.get')
    def test_check_connection_fail(self, mock_get):
        """Тест неудачного подключения."""
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response

        client = APIClient()
        result = client._check_connection()

        assert result is False

    @patch('api_client.APIClient._check_connection')
    @patch('api_client.requests.get')
    def test_fetch_aeroplanes_success(self, mock_get, mock_check):
        """Тест успешного получения данных."""
        mock_check.return_value = True

        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"states": [["abc123", "TEST", "Russia", None, None, None, None, 10000, None, 250, None, None]]}
        mock_get.return_value = mock_response

        client = APIClient()
        result = client.fetch_aeroplanes()

        assert len(result) == 1
        assert result[0][0] == "abc123"

    @patch('api_client.APIClient._check_connection')
    def test_fetch_aeroplanes_no_connection(self, mock_check):
        """Тест получения данных без подключения."""
        mock_check.return_value = False

        client = APIClient()
        result = client.fetch_aeroplanes()

        assert result == []

    @patch('api_client.APIClient._check_connection')
    @patch('api_client.requests.get')
    def test_fetch_aeroplanes_request_error(self, mock_get, mock_check):
        """Тест ошибки запроса."""
        mock_check.return_value = True
        # Мокируем RequestException
        mock_get.side_effect = RequestException("Connection error")

        client = APIClient()
        result = client.fetch_aeroplanes()

        assert result == []
