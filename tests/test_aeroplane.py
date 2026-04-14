import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from aeroplane import Aeroplane


class TestAeroplane:
    def test_creation(self):
        plane = Aeroplane("abc123", "TEST", "Russia", 10000, 250)
        assert plane.icao24 == "abc123"
        assert plane.callsign == "TEST"
        assert plane.country == "Russia"
        assert plane.altitude == 10000
        assert plane.velocity == 250

    def test_validation(self):
        plane = Aeroplane("", "", "", -100, -50)
        assert plane.icao24 == "Неизвестно"
        assert plane.altitude == 0

    def test_comparison(self):
        p1 = Aeroplane("1", "A", "RU", 10000, 200)
        p2 = Aeroplane("2", "B", "US", 15000, 300)
        assert p1 < p2
        assert p2 > p1

    def test_to_dict(self):
        plane = Aeroplane("test", "TEST", "UK", 12000, 280)
        data = plane.to_dict()
        assert data["icao24"] == "test"
        assert data["altitude"] == 12000
