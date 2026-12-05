# Завдання 1
# text = input("Введіть слова через пробіл: ")
# words = text.split()
# count_words = int(input("Введіть число: "))
# words.sort()
# print(words[:count_words])

# Завдання 2
# text = input("Введіть слова через пробіл: ")
#
# words = text.split()
# print(words)
# emails = []
#
# for word in words:
#     temp_list = [word, "@gmail.com"]
#     email = "".join(temp_list)
#     emails.append(email)
#
# print(emails)

# Завдання 3
answers = [
    "негативно",
    "скоріше негативно",
    "нейтрально",
    "скоріше позитивно",
    "позитивно",
]
count_answers = [0, 0, 0, 0, 0]
count_question = 1

while True:
    print("Варіанти відповідей")
    for i in range(len(answers)):
        print(f"{i + 1}. {answers[i]}")

    text = input(f"Введіть варіант відповіді на питання {count_question}: ")
    if text == "END":
        print("Завершення опитування")
        break

    if text == "1":
        count_answers[0] += 1
    elif text == "2":
        count_answers[1] += 1
    elif text == "3":
        count_answers[2] += 1
    elif text == "4":
        count_answers[3] += 1
    elif text == "5":
        count_answers[4] += 1
    else:
        print("Неправильний варіант відповіді.")
    count_question += 1
for answer in answers:
    ind = answers.index(answer)
    print(f"{count_answers[ind]} - {answers[ind]}")
