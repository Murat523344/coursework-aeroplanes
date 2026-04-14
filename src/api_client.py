"""Клиент для работы с API."""

import requests
from typing import List, Dict, Any


class APIClient:
    """Клиент для API OpenSky Network."""

    def __init__(self) -> None:
        self._base_url = "https://opensky-network.org/api/states/all"

    def _check_connection(self) -> bool:
        """Проверка подключения к API."""
        try:
            response = requests.get(self._base_url, params={"lamin": 0, "lomin": 0})
            return response.status_code == 200
        except requests.RequestException:
            return False

    def fetch_aeroplanes(self) -> List[Dict[str, Any]]:
        """Получение данных о самолетах."""
        if not self._check_connection():
            return []

        try:
            response = requests.get(self._base_url)
            response.raise_for_status()
            data = response.json()
            return data.get("states", [])
        except requests.RequestException:
            return []
