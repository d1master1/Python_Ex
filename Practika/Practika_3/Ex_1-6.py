print("""
Практическая № 3

Задание 1
""")
# Создание списка из 8 элементов
my_list = [10, 20, 30, 40, 50, 60, 70, 80]

# Вывести первые 4 элемента через срез
print("Первые 4 элемента:", my_list[:4])

# Вывести последние 3 элемента через отрицательные индексы
print("Последние 3 элемента:", my_list[-3:])

# Вывести элементы с шагом 2
print("Элементы с шагом 2:")
for i in range(0, len(my_list), 2):
    print(my_list[i])

print("\nЗадание 2")
# Создаем список сотрудников
employees = [
    {"name": "Иван Иванов", "salary": 50000},
    {"name": "Петр Петров", "salary": 60000},
    {"name": "Светлана Смирнова", "salary": 55000}
]

# Добавляем нескольких сотрудников с помощью append
employees.append({"name": "Мария Кузнецова", "salary": 62000})

# Добавляем список сотрудников с помощью extend
additional_employees = [
    {"name": "Алексей Попов", "salary": 48000},
    {"name": "Ольга Лебедева", "salary": 53000}
]
employees.extend(additional_employees)

# Вывод таблицы сотрудников
print(f"{'Имя':30} | {'Зарплата':10}")
print("-" * 45)
for emp in employees:
    print(f"{emp['name']:30} | {emp['salary']:10}")

# Удаление одного сотрудника по индексу
removed_employee = employees.pop(2)
print(f"\nУдален сотрудник: {removed_employee['name']}")

# Итоговый список после удаления
print("\nОбновленный список сотрудников:")
print(f"{'Имя':30} | {'Зарплата':10}")
print("-" * 45)
for emp in employees:
    print(f"{emp['name']:30} | {emp['salary']:10}")

print("\n" + "-" * 50 + "\n")

print("Задание 3")
# Создаем список чисел от 1 до 10
numbers = list(range(1, 11))

# Удаляем число 5
numbers.remove(5)

# Удаляем последний элемент
del numbers[-1]

# Проверка наличия числа 7
if 7 in numbers:
    print("Число 7 есть в списке.")
else:
    print("Число 7 отсутствует в списке.")

# Вывод оставшихся чисел в виде строки с выравниванием
numbers_str = ' | '.join(f"{num:2}" for num in numbers)
print("Оставшиеся числа:", numbers_str)

# Вычисление среднего значения с точностью до двух знаков
average = sum(numbers) / len(numbers)
print(f"Среднее значение: {average:.2f}")

print("\n" + "-" * 50 + "\n")

print("Задание 4")
# Создание списка услуг
services = [
    {"name": "Создание сайта", "price": 30000, "duration": 30},
    {"name": "SEO-продвижение", "price": 15000, "duration": 15},
    {"name": "Дизайн логотипа", "price": 5000, "duration": 7}
]


# Функция отображения услуг
def show_services(services):
    # Сортировка по цене
    sorted_services = sorted(services, key=lambda s: s["price"])
    # Заголовки таблицы
    print(f"{'Название':25} | {'Цена (руб.)':12} | {'Срок (дней)':12}")
    print("-" * 55)
    for s in sorted_services:
        print(f"{s['name']:25} | {s['price']:12} | {s['duration']:12}")


# Функция добавления услуги с проверкой
def add_service(services, name, price, duration):
    # Проверка цены
    if not (isinstance(price, (int, float))) or price <= 0:
        print("Ошибка: цена должна быть числом больше нуля.")
        return
    # Проверка срока
    if not (isinstance(duration, (int, float))) or duration <= 0:
        print("Ошибка: срок должен быть числом больше нуля.")
        return
    # Добавление услуги
    services.append({"name": name, "price": price, "duration": duration})


# Функция удаления услуги по названию
def remove_service_by_name(services, name):
    # Поиск по названию (игнорировать регистр)
    matches = [s for s in services if s['name'].lower() == name.lower()]
    if not matches:
        print("Услуга с таким названием не найдена.")
        return
    # Если есть несколько совпадений, выбрать по индексу
    print("Найденные услуги:")
    for idx, s in enumerate(matches):
        print(f"{idx}: {s['name']} - {s['price']} руб., {s['duration']} дней")
    try:
        index_str = input("Введите номер услуги, которую хотите удалить: ")
        index_to_remove = int(index_str)
        if 0 <= index_to_remove < len(matches):
            service_to_remove = matches[index_to_remove]
            services.remove(service_to_remove)
            print(f"Услуга '{service_to_remove['name']}' удалена.")
        else:
            print("Некорректный индекс.")
    except ValueError:
        print("Некорректный ввод.")


# Функция вычисления средней цены
def average_price(services):
    if not services:
        return 0
    total = sum(s['price'] for s in services)
    return total / len(services)


# Добавляем новые услуги
add_service(services, "Реклама в соцсетях", 20000, 10)
add_service(services, "Обучение персонала", 25000, 20)
add_service(services, "Поддержка сайта", 10000, 5)

# Вывод всех услуг
print("Все услуги:")
show_services(services)

# Удаление услуги по названию
name_to_remove = input("\nВведите название услуги для удаления: ")
remove_service_by_name(services, name_to_remove.lower())

# Вывод обновленного списка услуг
print("\nОбновленный список услуг:")
show_services(services)

# Вывод средней цены
avg = average_price(services)
print(f"\nСредняя цена всех услуг: {avg:.2f} руб.")
