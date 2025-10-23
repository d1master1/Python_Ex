# Задание 4

def get_score():
    while True:
        try:
            score = int(input("Введите число от 1 до 5: "))
            if 1 <= score <= 5:
                return score
            else:
                print("Ошибка: число должно быть от 1 до 5. Попробуйте снова.")
        except ValueError:
            print("Ошибка: введено не число. Попробуйте снова.")

#  Вызов функции
score = get_score()
print(f"Вы ввели: {score}")