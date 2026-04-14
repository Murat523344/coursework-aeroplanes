import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from aeroplane import Aeroplane
from utils import filter_by_country, sort_by_altitude, get_top_n


class TestUtils:
    @pytest.fixture
    def planes(self):
        return [
            Aeroplane("1", "A", "Russia", 10000, 200),
            Aeroplane("2", "B", "USA", 15000, 300),
            Aeroplane("3", "C", "Russia", 8000, 180),
        ]

    def test_filter_by_country(self, planes):
        result = filter_by_country(planes, "Russia")
        assert len(result) == 2

    def test_sort_by_altitude(self, planes):
        sorted_planes = sort_by_altitude(planes, descending=True)
        assert sorted_planes[0].altitude == 15000
        assert sorted_planes[-1].altitude == 8000

    def test_get_top_n(self, planes):
        top = get_top_n(planes, 2)
        assert len(top) == 2
        assert top[0].altitude == 15000
