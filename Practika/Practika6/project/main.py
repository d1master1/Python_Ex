import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from models.StudentManager import StudentManager


class ConsoleApp:
    def __init__(self):
        self.manager = StudentManager()
        self.data_file = "data/students.json"
        self.load_data()

    def load_data(self):
        if self.manager.load_from_json(self.data_file):
            print("Данные успешно загружены")
        else:
            print("Файл с данными не найден или поврежден. Будет создан новый.")

    def save_data(self):
        self.manager.save_to_json(self.data_file)
        print("Данные успешно сохранены")

    def show_menu(self):
        print("\n=== Управление студентами и группами ===")
        print("1. Добавить группу")
        print("2. Добавить студента")
        print("3. Показать все группы")
        print("4. Показать студентов группы")
        print("5. Сменить пароль студенту")
        print("6. Сохранить данные")
        print("7. Выйти")

    def add_group(self):
        name = input("Введите название группы: ").strip()
        if not name:
            print("Название группы не может быть пустым")
            return

        if self.manager.add_group(name):
            print(f"Группа '{name}' успешно добавлена")
        else:
            print(f"Группа '{name}' уже существует")

    def add_student(self):
        group_name = input("Введите название группы: ").strip()
        login = input("Введите логин студента: ").strip()
        password = input("Введите пароль студента: ").strip()
        name = input("Введите ФИО студента: ").strip()

        if not all([group_name, login, password, name]):
            print("Все поля должны быть заполнены")
            return

        success, message = self.manager.add_student_to_group(group_name, login, password, name)
        print(message)

    def change_password(self):
        login = input("Введите логин студента: ").strip()
        old_password = input("Введите старый пароль: ").strip()
        new_password = input("Введите новый пароль: ").strip()

        if not all([login, old_password, new_password]):
            print("Все поля должны быть заполнены")
            return

        success, message = self.manager.change_student_password(login, old_password, new_password)
        print(message)

    def run(self):
        while True:
            self.show_menu()
            choice = input("Выберите действие: ").strip()

            if choice == "1":
                self.add_group()
            elif choice == "2":
                self.add_student()
            elif choice == "3":
                self.manager.show_all_groups()
            elif choice == "4":
                group_name = input("Введите название группы: ").strip()
                self.manager.show_students_in_group(group_name)
            elif choice == "5":
                self.change_password()
            elif choice == "6":
                self.save_data()
            elif choice == "7":
                self.save_data()
                print("До свидания!")
                break
            else:
                print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    app = ConsoleApp()
    app.run()