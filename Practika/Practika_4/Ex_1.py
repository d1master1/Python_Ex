import string

# Ввод
text = input("Введите произвольный текст: ")

# Удаление
translator = str.maketrans('', '', string.punctuation)
clean_text = text.translate(translator)

# Разделение текста на слов
words = clean_text.split()

# Подсчет количества слов и символов
num_words = len(words)
num_characters = len(text)

# Поиск самого длинного слова и длины
longest_word = max(words, key=len) if words else ''
longest_word_length = len(longest_word)

# Получение уникальных слов и сортировка
unique_words = sorted(set(words), key=str.lower)

# Вывод
print(f"Всего слов в строке - {num_words}")
print(f"Всего символов в строке - {num_characters}")
print(f"Самое длинное слово - '{longest_word}', в нём {longest_word_length} символов")
print(f"Уникальные слова в строке ({len(unique_words)}):")
for word in unique_words:
    print(word)