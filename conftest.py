"""
Конфигурация для pytest.
Этот файл содержит общие настройки для всех тестов.
"""

import pytest


def pytest_configure(config):
    """Конфигурация pytest."""
    print("\n🚀 Запуск API автотестов...")


def pytest_sessionfinish(session, exitstatus):
    """Выполняется после завершения всех тестов."""
    if exitstatus == 0:
        print("🎉 Все тесты прошли успешно!")
    else:
        print("❌ Некоторые тесты не прошли.")


@pytest.fixture(scope="session", autouse=True)
def setup_tests():
    """Автоматическая фикстура для настройки тестов."""
    print("⚙️  Настройка тестового окружения...")
    yield
    print("🧹 Очистка после тестов...")
