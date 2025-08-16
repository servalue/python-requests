# Python API Автотесты

Простые автотесты для API используя Python + requests + pytest

## 🎯 Что тестируем

### API Endpoint:
- 🌐 **reqres.in** - тестовые CRUD операции (с бесплатным API ключом)

### HTTP Операции:
- 🔍 **GET** - получение данных
- ➕ **POST** - создание записей  
- ✏️ **PUT** - обновление данных
- ❌ **DELETE** - удаление записей

## 📁 Структура проекта

```
python-requests/
├── test_api.py         # Основные автотесты
├── conftest.py         # Конфигурация pytest
├── requirements.txt    # Зависимости
└── README.md          # Документация
```

## 🚀 Быстрый старт

### 1. Установка зависимостей:
```bash
pip install -r requirements.txt
```

### 2. API ключ:
**Важно:** reqres.in теперь требует API ключ. В коде уже используется бесплатный ключ `reqres-free-v1`.

Если нужен персональный ключ, получите его на [reqres.in](https://reqres.in/).

## 📊 Список тестов

| Тест | Описание | API |
|------|----------|-----|
| `test_get_users` | Получение списка пользователей | reqres.in |
| `test_create_user` | Создание нового пользователя | reqres.in |
| `test_update_user` | Обновление данных пользователя | reqres.in |
| `test_delete_user` | Удаление пользователя | reqres.in |


## 🚀 Примеры запуска тестов

### 📋 Все тесты

```bash
# Запуск всех тестов (минимальный вывод)
pytest test_api.py

# Все тесты с подробным выводом
pytest test_api.py -v

# Все тесты с выводом print сообщений
pytest test_api.py -s

# Все тесты с подробным выводом + print сообщения
pytest test_api.py -v -s

# Остановка на первой ошибке
pytest test_api.py -x

# Все тесты с коротким traceback при ошибках
pytest test_api.py -v --tb=short
```

### 🎯 Один конкретный тест

```bash
# Запуск одного теста
pytest test_api.py::test_get_users

# Один тест с подробным выводом
pytest test_api.py::test_get_users -v

# Один тест с отладкой (показать print)
pytest test_api.py::test_get_users -v -s

# Другие примеры одного теста
pytest test_api.py::test_create_user -v -s
pytest test_api.py::test_update_user -v -s
pytest test_api.py::test_delete_user -v -s
```

### 📊 Тесты с подробным логом

```bash
# Максимум информации при ошибках
pytest test_api.py -v -s --tb=long

# Подробный лог + остановка на первой ошибке
pytest test_api.py -v -s -x

# Подробный лог только для упавших тестов
pytest --lf -v -s

# Сначала упавшие, потом остальные
pytest --ff -v -s

# Показать какие тесты будут запущены (без выполнения)
pytest test_api.py --collect-only
```

### 🔧 Часто используемые комбинации

```bash
# 💡 Для разработки (самая полезная команда)
pytest test_api.py -v -s

# 🚀 Быстрая отладка одного теста
pytest test_api.py::test_get_users -v -s

# 🛑 Проверить все, остановиться на первой ошибке
pytest test_api.py -v -x

# 🔍 Только GET тесты
pytest test_api.py -k "get" -v -s

# 📝 Только POST/PUT/DELETE тесты  
pytest test_api.py -k "create or update or delete" -v -s

# 🔄 Только тесты создания и удаления
pytest test_api.py -k "create or delete" -v -s

# 🚫 Все тесты кроме GET
pytest test_api.py -k "not get" -v -s

# 📦 Ручной запуск (без pytest, всегда показывает print)
python test_api.py
```

### 🏷️ Полезные флаги pytest

| Флаг | Описание | Пример |
|------|----------|---------|
| `-v` | Подробный вывод с названиями тестов | `pytest -v` |
| `-s` | Показать print сообщения | `pytest -s` |
| `-x` | Остановиться на первой ошибке | `pytest -x` |
| `-k` | Фильтр тестов по названию | `pytest -k "get"` |
| `::` | Запуск конкретного теста | `pytest test_api.py::test_get_users` |
| `--tb=short` | Короткий traceback | `pytest --tb=short` |
| `--lf` | Только упавшие тесты | `pytest --lf` |
| `--ff` | Сначала упавшие тесты | `pytest --ff` |
| `--collect-only` | Показать список тестов | `pytest --collect-only` |

### 🎯 Рекомендуемые команды

```bash
# Для ежедневной разработки
pytest test_api.py -v -s

# Для отладки проблем
pytest test_api.py::test_create_user -v -s

# Для CI/CD
pytest test_api.py -v --tb=short

# Для быстрой проверки
pytest test_api.py -x
```