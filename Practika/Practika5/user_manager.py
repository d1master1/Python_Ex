import json
import os

FILE_NAME = 'users.json'

def load_users():
    """Загружает список пользователей из файла или создает его, если нет или файл пустой."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w', encoding='utf-8') as f:
            json.dump([], f, ensure_ascii=False, indent=4)
        return []
    else:
        try:
            with open(FILE_NAME, 'r', encoding='utf-8') as f:
                content = f.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except json.JSONDecodeError:
            return []

def save_users(users):
    """Сохраняет список пользователей в файл."""
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

def show_users(users):
    """Выводит всех пользователей в виде таблицы."""
    if not users:
        print("Список пользователей пуст")
        return
    print(f"{'ID':<5} {'Имя':<20} {'Email':<30} {'Город':<15} {'Статус':<10}")
    print('-' * 85)
    for user in users:
        print(f"{user['id']:<5} {user['name']:<20} {user['email']:<30} {user['city']:<15} {user['status']:<10}")

def add_user(users):
    """Добавляет нового пользователя."""
    name = input("Введите имя: ").strip()
    email = input("Введите email: ").strip()
    city = input("Введите город: ").strip()
    status = input("Введите статус (active/inactive): ").strip()
    if status not in ['active', 'inactive']:
        print("Некорректный статус. Установлено 'inactive' по умолчанию.")
        status = 'inactive'
    new_id = max([user['id'] for user in users], default=0) + 1
    user = {
        'id': new_id,
        'name': name,
        'email': email,
        'city': city,
        'status': status
    }
    users.append(user)
    print("Пользователь добавлен.")

def find_users_by_name(users):
    """Ищет пользователей по имени."""
    search_name = input("Введите имя для поиска: ").strip().lower()
    found = [user for user in users if search_name in user['name'].lower()]
    if not found:
        print("Пользователи не найдены")
    else:
        print(f"{'ID':<5} {'Имя':<20} {'Email':<30} {'Город':<15} {'Статус':<10}")
        print('-' * 85)
        for user in found:
            print(f"{user['id']:<5} {user['name']:<20} {user['email']:<30} {user['city']:<15} {user['status']:<10}")

def delete_user_by_id(users):
    """Удаляет пользователя по ID."""
    show_users(users)
    try:
        user_id = int(input("Введите ID пользователя для удаления: "))
    except ValueError:
        print("Некорректный ввод.")
        return
    for user in users:
        if user['id'] == user_id:
            users.remove(user)
            print("Пользователь удалён.")
            return
    print("Пользователь с таким ID не найден.")

def toggle_user_status(users):
    """Переключает статус пользователя по ID."""
    try:
        user_id = int(input("Введите ID пользователя для изменения статуса: "))
    except ValueError:
        print("Некорректный ввод.")
        return
    for user in users:
        if user['id'] == user_id:
            if user['status'] == 'active':
                user['status'] = 'inactive'
            else:
                user['status'] = 'active'
            print(f"Статус пользователя изменён на {user['status']}.")
            return
    print("Пользователь с таким ID не найден.")

def main():
    users = load_users()
    while True:
        print("\nМеню:")
        print("1 — Показать всех пользователей")
        print("2 — Добавить нового пользователя")
        print("3 — Найти пользователя по имени")
        print("4 — Удалить пользователя по ID")
        print("5 — Изменить статус пользователя")
        print("6 — Сохранить изменения в файл")
        print("7 — Выйти из программы")
        choice = input("Выберите действие (1-7): ").strip()

        if choice == '1':
            show_users(users)
        elif choice == '2':
            add_user(users)
        elif choice == '3':
            find_users_by_name(users)
        elif choice == '4':
            delete_user_by_id(users)
        elif choice == '5':
            toggle_user_status(users)
        elif choice == '6':
            save_users(users)
            print("Изменения сохранены.")
        elif choice == '7':
            save_users(users)
            print("Выход из программы.")
            break
        else:
            print("Некорректный выбор, попробуйте снова.")

if __name__ == "__main__":
    main()