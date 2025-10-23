# Задание 1 (+ дополнительное)

employees = []

def add_employee():
    while True:
        name = input("Введите имя и фамилию сотрудника: ").strip()
        if name:
            break
        else:
            print("Имя не может быть пустым!!! Попробуйте снова.")
    while True:
        try:
            salary_input = input("Введите зарплату сотрудника: ").strip()
            salary = float(salary_input)
            if salary < 0:
                print("Зарплата не может быть отрицательной!!! Попробуйте снова.")
                continue
            break
        except ValueError:
            print("Некорректный ввод зарплаты!!! Попробуйте снова.")
    employees.append({"name": name, "salary": salary})
    print(f"Сотрудник '{name}' с зарплатой {salary} добавлен успешно.\n")

def show_employees():
    if not employees:
        print("Сотрудников нет.\n")
    else:
        print("Список сотрудников:")
        for idx, emp in enumerate(employees, start=1):
            print(f"{idx}. {emp['name']} - Зарплата: {emp['salary']}")
        print()

def average_salary():
    if not employees:
        print("Сотрудников нет.\n")
    else:
        total_salary = sum(emp['salary'] for emp in employees)
        avg = total_salary / len(employees)
        print(f"Средняя зарплата всех сотрудников: {avg:.2f}\n")

def main():
    while True:
        print("Выберите действие:")
        print("1. Добавить сотрудника")
        print("2. Показать всех сотрудников")
        print("3. Показать среднюю зарплату")
        print("4. Выйти")
        choice = input("Введите номер действия: ").strip()

        try:
            choice_num = int(choice)
        except ValueError:
            print("Некорректный ввод!!! Пожалуйста, введите число от 1 до 4.\n")
            continue

        if choice_num == 1:
            add_employee()
        elif choice_num == 2:
            show_employees()
        elif choice_num == 3:
            average_salary()
        elif choice_num == 4:
            print("Завершение программы. До свидания!")
            break
        else:
            print("Некорректный выбор!!! Попробуйте снова.\n")

if __name__ == "__main__":
    main()