"""
Тестируем основные HTTP операции: GET, POST, PUT, DELETE
"""

import requests
import random
import string


# Базовый URL для тестирования
BASE_URL = 'https://reqres.in/api/users'

# Бесплатный API ключ от reqres.in
API_KEY = 'reqres-free-v1'

# Headers с авторизацией
HEADERS = {
    'x-api-key': API_KEY,
    'Content-Type': 'application/json'
}


def generate_random_name():
    """Генерирует случайное имя для тестов."""
    return "Test" + ''.join(random.choices(string.digits, k=4))


def test_get_users():
    """Тест получения списка пользователей (GET запрос)."""
    response = requests.get(f"{BASE_URL}?page=2", headers=HEADERS)
    
    # Для отладки выводим статус код
    print(f"Статус код: {response.status_code}")
    print(f"Ответ: {response.text[:200]}")  # Выводим только первые 200 символов ответа
    
    # Проверяем статус код
    assert response.status_code == 200
    
    # Проверяем структуру ответа
    data = response.json()
    assert "data" in data
    assert isinstance(data["data"], list)
    
    print(f"✅ GET тест прошел. Получено пользователей: {len(data['data'])}") # Выводим количество пользователей


def test_create_user():
    """Тест создания пользователя (POST запрос)."""
    # Подготавливаем данные
    test_data = {
        "name": generate_random_name(), 
        "job": "Automation Tester"
    }
    
    # Отправляем POST запрос
    response = requests.post(BASE_URL, json=test_data, headers=HEADERS)
    
    # Проверяем статус код
    assert response.status_code == 201
    
    # Проверяем ответ
    response_data = response.json()
    assert "id" in response_data
    assert response_data["name"] == test_data["name"]
    assert response_data["job"] == test_data["job"]
    
    print(f"✅ POST тест прошел. Создан пользователь с ID: {response_data['id']}") # Выводим ID созданного пользователя
    return response_data["id"]


def create_user_for_tests():
    """Вспомогательная функция для создания пользователя в других тестах."""
    test_data = {
        "name": generate_random_name(), 
        "job": "Automation Tester"
    }
    response = requests.post(BASE_URL, json=test_data, headers=HEADERS)
    response_data = response.json()
    return response_data["id"]


def test_update_user():
    """Тест обновления пользователя (PUT запрос)."""
    # Сначала создаем пользователя
    user_id = test_create_user()
    
    # Подготавливаем обновленные данные
    updated_data = {
        "name": generate_random_name(), 
        "job": "Updated Automation Tester"
    }
    
    # Отправляем PUT запрос
    response = requests.put(f"{BASE_URL}/{user_id}", json=updated_data, headers=HEADERS)
    
    # Проверяем статус код
    assert response.status_code == 200

    # Проверяем что данные обновились
    response_data = response.json()
    assert response_data["name"] == updated_data["name"]
    assert response_data["job"] == updated_data["job"]
    
    print(f"✅ PUT тест прошел. Обновлен пользователь ID: {user_id}")


def test_delete_user():
    """Тест удаления пользователя (DELETE запрос)."""
    # Сначала создаем пользователя
    user_id = test_create_user()
    
    # Удаляем пользователя
    response = requests.delete(f"{BASE_URL}/{user_id}", headers=HEADERS)
    
    # Проверяем статус код (204 = успешное удаление без содержимого)
    assert response.status_code == 204
    
    print(f"✅ DELETE тест прошел. Удален пользователь ID: {user_id}") # Выводим ID удаленного пользователя





if __name__ == "__main__":
    print("🚀 Запуск автотестов...")
    
    # Можно запустить тесты вручную
    test_get_users()
    test_create_user()
    test_update_user()
    test_delete_user()
    
    print("🎉 Все тесты выполнены!")
