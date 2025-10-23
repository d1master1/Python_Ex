import requests
import json

API_URL = "https://jsonplaceholder.typicode.com/users"
FILE_NAME = "users.json"

def fetch_and_save_users():
    response = requests.get(API_URL)
    if response.status_code == 200:
        print("Статус: 200 - Всё хорошо, данные успешно получены.")
        users = response.json()
        with open(FILE_NAME, 'w', encoding='utf-8') as f:
            json.dump(users, f, indent=4, ensure_ascii=False)
        print(f"Данные сохранены в файл {FILE_NAME}")
        return users
    else:
        print(f"Ошибка при получении данных. Статус код: {response.status_code}")
        return []

def load_users():
    try:
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Файл {FILE_NAME} не найден. Нужно сначала скачать данные.")
        return []

def save_users(users):
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

def search_by_name(users):
    while True:
        name_query = input("Введите имя для поиска (или 'exit' для выхода): ").strip()
        if name_query.lower() == 'exit':
            break
        results = [user for user in users if name_query.lower() in user['name'].lower()]
        if results:
            print(f"Найдено {len(results)} пользователя(-ей):")
            for user in results:
                print(f"ID: {user['id']}, Имя: {user['name']}, Город: {user['address']['city']}")
        else:
            print("Пользователи с таким именем не найдены.")

def search_by_city(users):
    while True:
        city_query = input("Введите название города для поиска (или 'exit' для выхода): ").strip()
        if city_query.lower() == 'exit':
            break
        results = [user for user in users if city_query.lower() in user['address']['city'].lower()]
        if results:
            print(f"Найдено {len(results)} пользователя(-ей):")
            for user in results:
                print(f"ID: {user['id']}, Имя: {user['name']}, Город: {user['address']['city']}")
        else:
            print("Пользователи из такого города не найдены.")

def delete_user_by_id(users):
    while True:
        try:
            user_id_input = input("Введите ID пользователя для удаления (или 'exit' для выхода): ").strip()
            if user_id_input.lower() == 'exit':
                break
            user_id = int(user_id_input)
            user_found = False
            for user in users:
                if user['id'] == user_id:
                    users.remove(user)
                    save_users(users)
                    print(f"Пользователь с ID {user_id} удален и файл обновлен.")
                    user_found = True
                    break
            if not user_found:
                print("Пользователь с таким ID не найден.")
        except ValueError:
            print("Пожалуйста, введите корректный числовой ID.")

def main():
    # Попытка загрузить существующие данные из файла
    users = load_users()
    if not users:
        # Если файл пуст или не найден, скачиваем новые данные
        users = fetch_and_save_users()

    while True:
        print("\nВыберите действие:")
        print("1. Поиск пользователей по имени")
        print("2. Поиск пользователей по городу")
        print("3. Удалить пользователя по ID")
        print("4. Выйти")
        choice = input("Введите номер действия: ").strip()

        if choice == '1':
            search_by_name(users)
        elif choice == '2':
            search_by_city(users)
        elif choice == '3':
            delete_user_by_id(users)
            # Обновляем список после удаления
            users = load_users()
        elif choice == '4':
            print("Выход из программы.")
            break
        else:
            print("Некорректный ввод. Попробуйте снова.")

if __name__ == "__main__":
    main()