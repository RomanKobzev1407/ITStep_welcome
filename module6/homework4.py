# Завдання 1
text = input("Введіть слова через пробіл: ")
words = text.split()
count_words = int(input("Введіть число: "))
words.sort()
print(words[:count_words])
