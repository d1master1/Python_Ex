# Задание 3

# Ввод оценок
score1 = int(input("Введите первую оценку 1: "))
score2 = int(input("Введите вторую оценку 2: "))
score3 = int(input("Введите вторую оценку 3: "))

def check_results(score1, score2, score3):
    # Вывод оценок в нужном формате
    print(f"Оценки: {score1} | {score2} | {score3} |")

    # Вычисление среднего балла
    average = (score1 + score2 + score3) / 3
    # Вывод среднего с точностью до двух знаков после запятой
    print(f"Средний балл: {average:.2f}")

# Вызов функции
check_results(score1, score2, score3)