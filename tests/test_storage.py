import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import tempfile
import json
import pytest
from storage import JSONStorage
from aeroplane import Aeroplane


class TestStorage:
    @pytest.fixture
    def temp_storage(self):
        # Создаем временный файл с пустым списком JSON
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False, mode='w') as tmp:
            json.dump([], tmp)
            tmp_path = tmp.name
        
        storage = JSONStorage(tmp_path)
        yield storage
        
        # Удаляем файл после теста
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)

    def test_add_and_get(self, temp_storage):
        plane = Aeroplane("test123", "TEST", "RU", 10000, 250)
        temp_storage.add(plane)
        
        data = temp_storage.get_all()
        assert len(data) == 1
        assert data[0]["icao24"] == "test123"
        assert data[0]["callsign"] == "TEST"
        assert data[0]["country"] == "RU"

    def test_no_duplicates(self, temp_storage):
        plane = Aeroplane("test123", "TEST", "RU", 10000, 250)
        temp_storage.add(plane)
        temp_storage.add(plane)
        
        data = temp_storage.get_all()
        assert len(data) == 1

    def test_clear(self, temp_storage):
        plane = Aeroplane("test123", "TEST", "RU", 10000, 250)
        temp_storage.add(plane)
        assert len(temp_storage.get_all()) == 1
        
        temp_storage.clear()
        data = temp_storage.get_all()
        assert len(data) == 0

    def test_add_all(self, temp_storage):
        planes = [
            Aeroplane("1", "A", "RU", 10000, 250),
            Aeroplane("2", "B", "US", 15000, 300),
            Aeroplane("3", "C", "RU", 8000, 200),
        ]
        
        count = temp_storage.add_all(planes)
        assert count == 3
        
        data = temp_storage.get_all()
        assert len(data) == 3

    def test_get_all_empty(self, temp_storage):
        data = temp_storage.get_all()
        assert data == []
