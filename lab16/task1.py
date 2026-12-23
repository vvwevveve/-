words = input("Введите слова через пробел: ").split()
unique_words = set(words)

print("Уникальных слов:", len(unique_words))
print("Список слов:", *sorted(unique_words))