#!/usr/bin/env python3
import subprocess
import sys
import os
from pathlib import Path
import time


def run_tests():
    """Скрипт для запуска тестов"""
    print("=" * 60)
    print("🚀 Запуск UI тестов для effective-mobile.ru")
    print("=" * 60)

    # Создание директорий для отчетов
    Path("./allure-results").mkdir(exist_ok=True)
    Path("./reports").mkdir(exist_ok=True)

    # Команда для запуска тестов
    cmd = [
        "python", "-m", "pytest",
        "tests/",
        "-v",
        "--alluredir=./allure-results",
        "--html=./reports/report.html",
        "--self-contained-html",
    ]

    print(f"Команда: {' '.join(cmd)}")
    print("=" * 60)

    start_time = time.time()

    try:
        # Запускаем тесты
        result = subprocess.run(cmd, check=False)

        elapsed_time = time.time() - start_time

        print("\n" + "=" * 60)
        print("📊 РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ")
        print("=" * 60)

        if result.returncode == 0:
            print(f"✅ Все тесты прошли успешно!")
        elif result.returncode == 1:
            print(f"⚠️  Некоторые тесты не прошли")
        elif result.returncode == 2:
            print(f"❌ Ошибка при запуске тестов")
        elif result.returncode == 3:
            print(f"🚫 Тесты были прерваны")
        elif result.returncode == 4:
            print(f"📊 Ошибка при генерации отчетов")
        elif result.returncode == 5:
            print(f"🔍 Не найдены тесты")

        print(f"⏱️  Время выполнения: {elapsed_time:.2f} сек")

        # Проверяем наличие отчета
        if Path("./reports/report.html").exists():
            print("\n📁 Отчеты сохранены:")
            print(f"   - {os.path.abspath('./reports/report.html')}")

        return result.returncode

    except KeyboardInterrupt:
        print("\n⏹️  Тестирование прервано пользователем")
        return 130
    except FileNotFoundError:
        print("\n❌ Ошибка: pytest не найден. Установите pytest: pip install pytest")
        return 1
    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(run_tests())