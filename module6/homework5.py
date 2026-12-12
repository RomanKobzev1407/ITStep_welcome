# Завдання 1
import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

secret_word = random.choice(words)

while True:
    print(words)
    user_word = input("Введіть загадане слово: ")
    user_word = user_word.lower()
    count_letters = len(user_word)
    if count_letters != 5:
        print("Слово повинен бути з 5 літер.")
        continue

    if user_word == "END":
        print(f"Загадане слово: {secret_word}")
        break

    if user_word == secret_word:
        print("Вірно!")
        break

    correct_letters = []
    misplaced_letters = []

    correct_letter = 0
    misplaced_letter = 0

    for i in range(5):
        for j in range(5):
            if secret_word[i] == user_word[j]:
                if i == j:
                    correct_letter += 1
                    correct_letters.append(secret_word[i])
                else:
                    misplaced_letter += 1
                    misplaced_letters.append(secret_word[i])

    print(f"Літер в правильному місці: {correct_letter}")
    print(f"Список літер в правильному місці: {correct_letters}")
    print(f"Літер, що є в слові, але в неправильному місці: {misplaced_letter}")
    print(f"Список літер в неправильному місці: {misplaced_letters}")
