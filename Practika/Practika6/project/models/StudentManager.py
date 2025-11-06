import json
import os
from .Student import Student
from .Group import Group


class StudentManager:
    def __init__(self):
        self.__groups = []

    def add_group(self, name):
        if not any(group.get_name() == name for group in self.__groups):
            self.__groups.append(Group(name))
            return True
        return False

    def add_student_to_group(self, group_name, login, password, name):
        group = self.__find_group(group_name)
        if group is None:
            return False, "Группа не найдена"

        if self.find_student(login) is not None:
            return False, "Студент с таким логином уже существует"

        student = Student(login, password, name, group_name)
        group.add_student(student)
        return True, "Студент успешно добавлен"

    def __find_group(self, name):
        for group in self.__groups:
            if group.get_name() == name:
                return group
        return None

    def find_student(self, login):
        for group in self.__groups:
            student = group.find_student(login)
            if student is not None:
                return student
        return None

    def change_student_password(self, login, old_password, new_password):
        student = self.find_student(login)
        if student is None:
            return False, "Студент не найден"

        if student.change_password(old_password, new_password):
            return True, "Пароль успешно изменен"
        else:
            return False, "Неверный старый пароль"

    def show_all_groups(self):
        if not self.__groups:
            print("Группы не найдены")
            return

        print("Список всех групп:")
        for i, group in enumerate(self.__groups, 1):
            print(f"{i}. {group.get_name()} - студентов: {len(group.get_students())}")

    def show_students_in_group(self, group_name):
        group = self.__find_group(group_name)
        if group is None:
            print("Группа не найдена")
            return

        students = group.get_students()
        if not students:
            print(f"В группе {group_name} нет студентов")
            return

        print(f"Студенты группы {group_name}:")
        for i, student in enumerate(students, 1):
            print(f"{i}. {student.get_info()}")

    def save_to_json(self, filename):
        data = {
            "groups": [group.to_dict() for group in self.__groups]
        }

        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_json(self, filename):
        if not os.path.exists(filename):
            return False

        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self.__groups = []
            for group_data in data.get("groups", []):
                group = Group.from_dict(group_data)
                self.__groups.append(group)

            return True
        except (json.JSONDecodeError, KeyError):
            return False