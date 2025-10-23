input_str = "name=Артур;age=18;group=ИС-4;grade_exam=4.5"

# Разделение строки
parts = input_str.split(';')

# Создание словаря из частей строки
student = {}
for part in parts:
    key_value = part.split('=')
    if len(key_value) == 2:
        key = key_value[0]
        value = key_value[1]
        student[key] = value

# Добавление параметра "status"
student["status"] = "учится"

# Вывод
print(student)

print(f"Имя студента: {student['name']}")
print(f"Возраст: {student['age']}")
print(f"Группа: {student['group']}")
print(f"Средний балл экзамена: {student['grade_exam']}")
print(f"Статус: {student['status']}")