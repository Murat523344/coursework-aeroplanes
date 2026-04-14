"""Вспомогательные функции."""

from typing import List
from src.aeroplane import Aeroplane


def filter_by_country(aeroplanes: List[Aeroplane], country: str) -> List[Aeroplane]:
    """Фильтрация по стране."""
    if not country:
        return aeroplanes
    return [p for p in aeroplanes if p.country.lower() == country.lower()]


def sort_by_altitude(aeroplanes: List[Aeroplane], descending: bool = True) -> List[Aeroplane]:
    """Сортировка по высоте."""
    return sorted(aeroplanes, key=lambda p: p.altitude, reverse=descending)


def get_top_n(aeroplanes: List[Aeroplane], n: int) -> List[Aeroplane]:
    """Получение топ N самолетов по высоте."""
    if n <= 0:
        return []
    sorted_planes = sort_by_altitude(aeroplanes, descending=True)
    return sorted_planes[:n]


def print_aeroplanes(aeroplanes: List[Aeroplane]) -> None:
    """Красивый вывод списка самолетов."""
    if not aeroplanes:
        print("\n❌ Самолеты не найдены\n")
        return

    print("\n" + "=" * 70)
    print(f"📋 Найдено самолетов: {len(aeroplanes)}")
    print("=" * 70)
    for i, plane in enumerate(aeroplanes, 1):
        print(f"{i:3d}. {plane}")
    print("=" * 70)
