
import data
import sender_stand_request
import requests

# Функция для генерации тестовых данных
def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body

# Позитивные проверки
def positive_assert(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    
    assert user_response.status_code == 201, f"Ожидался код 201, получен {user_response.status_code}"
    assert user_response.json().get("authToken", "") != "", "Отсутствует authToken"
    
    users_table_response = sender_stand_request.get_users_table()
    assert users_table_response.status_code == 200, "Не удалось получить таблицу пользователей"
    
    # Более надежная проверка через поиск по уникальным данным
    user_data = [
        user_body["firstName"],
        user_body["phone"],
        user_body["address"],
        user_response.json()["authToken"]
    ]
    
    assert any(",".join(user_data) in line for line in users_table_response.text.splitlines()), "Пользователь не найден в таблице"

# Негативные проверки
def negative_assert(first_name, expected_status=400, expected_message=None):
    user_body = get_user_body(first_name)
    response = sender_stand_request.post_new_user(user_body)
    
    assert response.status_code == expected_status, f"Ожидался код {expected_status}, получен {response.status_code}"
    
    if expected_message:
        response_json = response.json()
        assert response_json.get("message", "") == expected_message, f"Неверное сообщение об ошибке: {response_json.get('message', '')}"

# Тест 1: Создание пользователя с именем из 2 букв
def test_create_user_2_letter_first_name():
    positive_assert("Aa")

# Тест 2: Создание пользователя с именем из 15 букв
def test_create_user_15_letter_first_name():
    positive_assert("Ааааааааааааааа")

# Тест 3: Ошибка при создании с именем из 1 буквы
def test_create_user_1_letter_first_name():
    expected_message = "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, длина должна быть не менее 2 и не более 15 символов"
    negative_assert("A", expected_message=expected_message)

# Тест 4: Ошибка при создании с именем из 16 букв
def test_create_user_16_letter_first_name():
    expected_message = "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, длина должна быть не менее 2 и не более 15 символов"
    negative_assert("Абвгдежзийклмнопр", expected_message=expected_message)

# Тест 5: Разрешены английские буквы в имени
def test_create_user_english_letters_first_name():
    positive_assert("John")

# Тест 6: Разрешены русские буквы в имени
def test_create_user_russian_letters_first_name():
    positive_assert("Мария")

# Тест 7: Запрещены пробелы в имени
def test_create_user_has_space_first_name():
    expected_message = "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, длина должна быть не менее 2 и не более 15 символов"
    negative_assert("Человек Икс", expected_message=expected_message)

# Тест 8: Запрещены спецсимволы в имени
def test_create_user_has_special_symbol_first_name():
    expected_message = "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, длина должна быть не менее 2 и не более 15 символов"
    negative_assert("№%@", expected_message=expected_message)

# Тест 9: Запрещены цифры в имени
def test_create_user_has_number_first_name():
    expected_message = "Имя пользователя введено некорректно. Имя может содержать только русские или латинские буквы, длина должна быть не менее 2 и не более 15 символов"
    negative_assert("123", expected_message=expected_message)