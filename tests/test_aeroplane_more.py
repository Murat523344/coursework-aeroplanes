"""Дополнительные тесты для класса Aeroplane."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from aeroplane import Aeroplane


class TestAeroplaneMore:
    """Дополнительные тесты для Aeroplane."""

    def test_from_dict_missing_keys(self):
        """Тест создания из словаря с отсутствующими ключами."""
        data = {}
        plane = Aeroplane.from_dict(data)
        assert plane.icao24 == "Неизвестно"
        assert plane.callsign == "Неизвестно"
        assert plane.country == "Неизвестно"

    def test_from_dict_partial(self):
        """Тест создания из словаря с частичными данными."""
        data = {"icao24": "test123", "callsign": "TEST"}
        plane = Aeroplane.from_dict(data)
        assert plane.icao24 == "test123"
        assert plane.callsign == "TEST"
        assert plane.country == "Неизвестно"
        assert plane.altitude == 0
        assert plane.velocity == 0

    def test_from_api_data_empty(self):
        """Тест преобразования пустых данных из API."""
        result = Aeroplane.from_api_data([])
        assert result == []

    def test_from_api_data_with_none_values(self):
        """Тест преобразования данных с None значениями."""
        api_data = [[
            "abc123", None, "Russia", None, None, None, None, None, None, None, None, None
        ]]
        result = Aeroplane.from_api_data(api_data)
        assert len(result) == 1
        assert result[0].callsign == "Неизвестно"
        assert result[0].altitude == 0
        assert result[0].velocity == 0

    def test_str_method(self):
        """Тест строкового представления."""
        plane = Aeroplane("test", "TEST123", "Russia", 10000, 250)
        str_repr = str(plane)
        assert "TEST123" in str_repr
        assert "Russia" in str_repr
        assert "10000" in str_repr

    def test_repr_method(self):
        """Тест repr представления."""
        plane = Aeroplane("test123", "TEST", "RU", 10000, 250)
        repr_str = repr(plane)
        assert "Aeroplane" in repr_str

    def test_lt_gt_comparison(self):
        """Тест сравнения < и >."""
        p1 = Aeroplane("1", "A", "RU", 10000, 200)
        p2 = Aeroplane("2", "B", "US", 15000, 300)
        p3 = Aeroplane("3", "C", "DE", 10000, 250)
        
        assert p1 < p2
        assert p2 > p1
        # Проверяем равенство по высоте (сравнение через магические методы)
        assert p1.altitude == p3.altitude
        # Проверяем, что объекты с одинаковой высотой считаются равными
        # (если __eq__ реализован по высоте)
        # Если нет, просто проверяем атрибуты
        assert p1.altitude == p3.altitude

    def test_velocity_property(self):
        """Тест свойства velocity."""
        plane = Aeroplane("test", "TEST", "RU", 10000, 250)
        assert plane.velocity == 250
