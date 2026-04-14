"""Главный модуль программы."""

import sys
import os

# Добавляем путь к папке src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from api_client import APIClient
from aeroplane import Aeroplane
from storage import JSONStorage
from utils import filter_by_country, get_top_n, print_aeroplanes


def main():
    """Основная функция."""
    print("\n" + "=" * 60)
    print("🛩️  СИСТЕМА ОТСЛЕЖИВАНИЯ САМОЛЕТОВ  🛩️")
    print("=" * 60)

    client = APIClient()
    storage = JSONStorage()
    current_planes = []

    while True:
        print("\n" + "-" * 50)
        print("1. 📡 Получить данные о самолетах")
        print("2. 🏆 Топ N по высоте")
        print("3. 🌍 Фильтр по стране")
        print("4. 💾 Сохранить в файл")
        print("5. 📁 Показать сохраненные")
        print("6. 🗑️ Очистить сохраненные")
        print("0. 🚪 Выход")
        print("-" * 50)

        choice = input("\nВаш выбор: ").strip()

        if choice == "0":
            print("\n👋 До свидания!")
            break

        elif choice == "1":
            print("\n⏳ Загрузка данных...")
            data = client.fetch_aeroplanes()
            if data:
                current_planes = Aeroplane.from_api_data(data)
                print_aeroplanes(current_planes)
            else:
                print("❌ Не удалось загрузить данные")

        elif choice == "2":
            if not current_planes:
                print("\n⚠️ Сначала загрузите данные (пункт 1)")
                continue
            try:
                n = int(input("Введите количество: "))
                top = get_top_n(current_planes, n)
                print_aeroplanes(top)
            except ValueError:
                print("❌ Введите число")

        elif choice == "3":
            if not current_planes:
                print("\n⚠️ Сначала загрузите данные (пункт 1)")
                continue
            country = input("Введите страну: ").strip()
            filtered = filter_by_country(current_planes, country)
            print_aeroplanes(filtered)

        elif choice == "4":
            if not current_planes:
                print("\n⚠️ Сначала загрузите данные (пункт 1)")
                continue
            count = storage.add_all(current_planes)
            print(f"✅ Сохранено {count} самолетов")

        elif choice == "5":
            saved = storage.get_all()
            if saved:
                planes = [Aeroplane.from_dict(p) for p in saved]
                print_aeroplanes(planes)
            else:
                print("\n📭 Нет сохраненных данных")

        elif choice == "6":
            confirm = input("Очистить все данные? (y/n): ").lower()
            if confirm == "y":
                storage.clear()
                print("✅ Данные очищены")
            else:
                print("❌ Отменено")

        else:
            print("❌ Неверный выбор")


if __name__ == "__main__":
    main()
