"""Класс для работы с хранилищем данных."""

import json
import os
from typing import List, Dict, Any
from src.aeroplane import Aeroplane


class JSONStorage:
    """Хранилище данных в JSON файле."""

    def __init__(self, filename: str = "data/aeroplanes.json") -> None:
        self._filename = filename
        self._init_file()

    def _init_file(self) -> None:
        """Создание файла если не существует."""
        directory = os.path.dirname(self._filename)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        if not os.path.exists(self._filename):
            self._save([])

    def _load(self) -> List[Dict[str, Any]]:
        """Загрузка данных из файла."""
        with open(self._filename, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save(self, data: List[Dict[str, Any]]) -> None:
        """Сохранение данных в файл."""
        with open(self._filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def get_all(self) -> List[Dict[str, Any]]:
        """Получение всех данных."""
        return self._load()

    def add(self, aeroplane: Aeroplane) -> None:
        """Добавление самолета."""
        data = self._load()
        plane_dict = aeroplane.to_dict()
        exists = any(item.get("icao24") == plane_dict["icao24"] for item in data)
        if not exists:
            data.append(plane_dict)
            self._save(data)

    def add_all(self, aeroplanes: List[Aeroplane]) -> int:
        """Добавление нескольких самолетов."""
        count = 0
        for plane in aeroplanes:
            self.add(plane)
            count += 1
        return count

    def clear(self) -> None:
        """Очистка всех данных."""
        self._save([])
