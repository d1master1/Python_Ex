# Список товаров
products = [
    {"name": "Телефон", "price": 60000, "quantity": 10, "category": "Электроника"},
    {"name": "Ноутбук", "price": 85000, "quantity": 5, "category": "Электроника"},
    {"name": "Книга", "price": 1500, "quantity": 0, "category": "Книги"},
    {"name": "Мышь", "price": 2000, "quantity": 15, "category": "Электроника"},
    {"name": "Клавиатура", "price": 3000, "quantity": 0, "category": "Электроника"}
]

# Отсортировать по цене по возрастанию
sorted_asc = sorted(products, key=lambda x: x['price'])

# Товары с количеством > 0
available_products = list(filter(lambda x: x['quantity'] > 0, products))

# Общая стоимость всех товаров
total_value = sum(p['price'] * p['quantity'] for p in products)

# Самая дорогая и самая дешевая позиция
most_expensive = max(products, key=lambda x: x['price'])
cheapest = min(products, key=lambda x: x['price'])

# Подготовка группировки по товару для вывода
from collections import defaultdict
grouped = defaultdict(list)
for p in products:
    grouped[p['name']].append(p)

# Вывод
print("Вывод товаров по возрастанию цены:")
for p in sorted_asc:
    print(f"Товар - {p['name']} | Цена - {p['price']:>5} | Категория - {p['category']}")

print("-" * 70)

print("Вывод товаров, у которых количество товаров больше нуля:")
for p in available_products:
    print(f"Товар - {p['name']} | Цена - {p['price']:>5} | Категория - {p['category']}")

print("-" * 70)

print(f"Товар: {most_expensive['name']}")
print(f"Цена за штуку: {most_expensive['price']:>8.2f} руб.")
print(f"Количество: {most_expensive['quantity']}")
print(f"Итоговая стоимость: {most_expensive['price'] * most_expensive['quantity']:>10,.2f} руб.")

print("-" * 70)

print(f"Товар: {cheapest['name']}")
print(f"Цена за штуку: {cheapest['price']:>8.2f} руб.")
print(f"Количество: {cheapest['quantity']}")
print(f"Итоговая стоимость: {cheapest['price'] * cheapest['quantity']:>10,.2f} руб.")

print("-" * 70)

print(f"Итоговая стоимость всех товаров - {total_value:>10,.2f} руб.")

print("-" * 70)

# Самая дорогая позиция
print(f"Самая дорогая позиция: {most_expensive['name']} - {most_expensive['price']:.2f} руб.")

# Самая дешевая позиция
print(f"Самая дешевая позиция: {cheapest['name']} - {cheapest['price']:.2f} руб.")