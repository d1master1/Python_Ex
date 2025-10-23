# Задание 2-3

# Создание 3 новых студентов
students = [
    {"name": "Иван Баранцев", "scores": [4, 4, 5]},
    {"name": "Пудж Мясников", "scores": [3, 4, 2]},
    {"name": "Унтевский Руслан", "scores": [4, 5, 5]}
]

def check_results(students):
    for student in students:
        scores = student["scores"]
        # Вывод имени
        print(f"Студент: {student['name']}")
        # Вывод оценок через " | "
        scores_str = " | ".join(str(score) for score in scores)
        print(f"Оценки: {scores_str}")
        # Вычисление среднего балла
        average = round(sum(scores) / len(scores), 2)
        print(f"Средний балл: {average}\n")

# Вызов функции
check_results(students)