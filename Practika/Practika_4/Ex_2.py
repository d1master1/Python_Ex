# Структура данных для хранения студентов — список словарей
students = []

def add_student(name, age, grades, status):
    student = {
        'name': name,
        'age': age,
        'grades': grades,
        'status': status
    }
    students.append(student)

def calculate_average(grades):
    if not grades:
        return 0
    return sum(grades) / len(grades)

# Добавление
add_student("Аркадий", 20, [3, 2, 3, 5], "учится")
add_student("Максим", 20, [5, 5, 4, 5], "учится")
add_student("Брайн", 17, [4, 4, 3, 5], "отчислен")
add_student("Алекс", 20, [2, 3, 3, 5], "учится")

# Ввод
print(f"Добавлен студент вручную. Его имя - {students[0]['name']}, его возраст - {students[0]['age']}")
print(f"Добавлен студент вручную. Его имя - {students[1]['name']}, его возраст - {students[1]['age']}")

print("-" * 50)
print("Список студентов:")

# Вывод
for s in students:
    avg = calculate_average(s['grades'])
    print(f"Имя - {s['name']}, возраст - {s['age']}, оценки - {' | '.join(map(str, s['grades']))}, статус - {s['status']}, средний балл = {avg:.2f}")

print("-" * 50)

# Студент с самым высоким средним баллом
top_student = max(students, key=lambda s: calculate_average(s['grades']))
top_avg = calculate_average(top_student['grades'])
print(f"Самый высокий балл у студента {top_student['name']}, его средний балл = {top_avg:.2f}")

print("-" * 50)

# Студенты со средним баллом >= 4.0
print("Список студентов с средним баллом >= 4.0:")
for s in students:
    avg = calculate_average(s['grades'])
    if avg >= 4.0:
        print(f"Имя - {s['name']}, средний балл = {avg:.2f}")

print("-" * 50)

# Отчисленные студенты
expelled_students = [s for s in students if s['status'] == "отчислен"]
print(f"Количество отчисленных студентов = {len(expelled_students)}")
for s in expelled_students:
    print(f"Имя - {s['name']}, оценки - {' | '.join(map(str, s['grades']))}")