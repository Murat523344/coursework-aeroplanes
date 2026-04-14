"""Дополнительные тесты для утилит."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from aeroplane import Aeroplane
from utils import filter_by_country, sort_by_altitude, get_top_n, print_aeroplanes


class TestUtilsMore:
    """Дополнительные тесты для утилит."""

    @pytest.fixture
    def planes(self):
        return [
            Aeroplane("1", "A", "Russia", 10000, 200),
            Aeroplane("2", "B", "USA", 15000, 300),
            Aeroplane("3", "C", "Russia", 8000, 180),
            Aeroplane("4", "D", "Germany", 12000, 250),
        ]

    def test_filter_by_country_empty(self, planes):
        """Тест фильтрации с пустой страной."""
        result = filter_by_country(planes, "")
        assert len(result) == len(planes)

    def test_filter_by_country_not_found(self, planes):
        """Тест фильтрации по несуществующей стране."""
        result = filter_by_country(planes, "France")
        assert len(result) == 0

    def test_sort_by_altitude_ascending(self, planes):
        """Тест сортировки по возрастанию."""
        sorted_planes = sort_by_altitude(planes, descending=False)
        assert sorted_planes[0].altitude == 8000
        assert sorted_planes[-1].altitude == 15000

    def test_get_top_n_zero(self, planes):
        """Тест топ 0."""
        result = get_top_n(planes, 0)
        assert result == []

    def test_get_top_n_negative(self, planes):
        """Тест отрицательного N."""
        result = get_top_n(planes, -5)
        assert result == []

    def test_get_top_n_more_than_list(self, planes):
        """Тест топ больше чем список."""
        result = get_top_n(planes, 10)
        assert len(result) == len(planes)

    def test_print_aeroplanes_empty(self, capsys):
        """Тест вывода пустого списка."""
        print_aeroplanes([])
        captured = capsys.readouterr()
        assert "❌ Самолеты не найдены" in captured.out

    def test_print_aeroplanes_with_data(self, capsys, planes):
        """Тест вывода списка самолетов."""
        print_aeroplanes(planes[:2])
        captured = capsys.readouterr()
        assert "Найдено самолетов: 2" in captured.out
        assert "A" in captured.out
        assert "B" in captured.out
