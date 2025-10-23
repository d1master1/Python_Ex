# Задание 1

employees = []

def add_employee():
    while True:
        name = input("Введите имя и фамилию сотрудника: ").strip()
        if name:
            break
        else:
            print("Имя не может быть пустым!!! Попробуйте снова.")
    while True:
        salary_input = input("Введите зарплату сотрудника: ").strip()
        try:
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
        print("Сотрудников нет.")
    else:
        print("Список сотрудников:")
        for idx, emp in enumerate(employees, start=1):
            print(f"{idx}. {emp['name']} - Зарплата: {emp['salary']}")
    print()

def average_salary():
    if not employees:
        print("Сотрудников нет.")
    else:
        total_salary = sum(emp['salary'] for emp in employees)
        average = total_salary / len(employees)
        print(f"Средняя зарплата всех сотрудников: {average:.2f}")
    print()

def main():
    while True:
        print("Выберите действие:")
        print("1. Добавить сотрудника")
        print("2. Показать всех сотрудников")
        print("3. Показать среднюю зарплату")
        print("4. Выйти")
        choice = input("Введите номер действия: ").strip()

        if choice == '1':
            add_employee()
        elif choice == '2':
            show_employees()
        elif choice == '3':
            average_salary()
        elif choice == '4':
            print("Завершение программы. До свидания!")
            break
        else:
            print("Некорректный выбор!!! Попробуйте снова.\n")

if __name__ == "__main__":
    main()