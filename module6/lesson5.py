# Завдання 1
# bad_names = [
#     " іванов пЕТРО",
#     "сидорЕНКО марія ",
#     " Коваленко    АНДРІЙ",
#     " мИХАЙЛЕНКО оЛЕНА   ",
# ]
# corrected_names = []
#
# for i in range(len(bad_names)):
#     bad_names[i] = bad_names[i].lower()
#     bad_names[i] = bad_names[i].strip()
#     string_list = bad_names[i].split()
#     bad_names[i] = " ".join(string_list)
#     bad_names[i] = bad_names[i].title()
#     corrected_names.append(bad_names[i])
# print(corrected_names)

# має бути
# corrected_names = [
#     "Іванов Петро",
#     "Сидоренко Марія",
#     "Коваленко Андрій",
#     "Михайленко Олена",
# ]

# Завдання 2
# bad_passwords = [
#     "1234 5678 9012 3456",  # ОК
#     " 4444-3333-2222-1111",  # OK
#     "abcd efgh ijkl mnop",  # wrong
#     "000011112222333",  # wrong(15 цифр)
#     "9999-8888-7777-6666",  # OK
#     "1111 2222 3333 4444 extra",  # wrong(є літери)
#     "5555-6666-7777-8888",  # OK
# ]
#
# hidden_passwords = []
# temp_string = []
# for bad_password in bad_passwords:
#     string_list = bad_password.split()
#     bad_password = "".join(string_list)
#
#     string_list = bad_password.split("-")
#     bad_password = "".join(string_list)
#
#     if bad_password.isdigit() and len(bad_password) == 16:
#         bad_password = bad_password[:4] + "*" * 8 + bad_password[-4:]
#         hidden_passwords.append(bad_password)
#
# print(hidden_passwords)

# Завдання 3
# name_students = []
# age_students = []
# special_students = []
# grades_students = []
# while True:
#     print("Варіанти дії")
#     print("1. Додати нового студента")
#     print("2. Переглянути всіх студентів")
#     print("3. Знайти студента за прізвищем")
#     print("4. Додати оцінку студенту")
#     print("5. Показати середній бал студента")
#     print("6. Видалити студента")
#     print("7. Вихід")
#
#     action = int(input("Введіть варіант дії: "))
#     if action == 7:
#         print("Завершення роботи")
#         break
#
#     if action < 1 or action > 7:
#         print("Неправильний варіант дії")
#         continue
#
#     if action == 1:
#         name_student = input("Введіть прізвище та ім'я студента: ")
#         name_students.append(name_student)
#         age_student = int(input("Введіть вік студента: "))
#         age_students.append(age_student)
#         special_student = input("Введіть спеціальність студента: ")
#         special_students.append(special_student)
#         grades_students.append("")
#
#     elif action == 2:
#         for i in range(len(name_students)):
#             print(f"{name_students[i]} {age_students[i]} {special_students[i]} ")
#
#     elif action == 3:
#         surname = input("Введіть прізвище студента: ")
#         for name_student in name_students:
#             if surname in name_student:
#                 ind = name_students.index(surname)
#                 print(
#                    f"{name_students[ind]} {age_students[ind]} {special_students[ind]}"
#                 )
#
#     elif action == 4:
#         surname = input("Введіть прізвище студента: ")
#         for name_student in name_students:
#             if surname in name_student:
#                 ind = name_students.index(name_student)
#                 grade = input("Введіть оцінку: ")
#                 grades_students[ind] = grades_students[ind] + " " + grade
#                 print(f"{name_students[ind]} Оцінки: {grades_students[ind]}")
#
#     elif action == 5:
#         surname = input("Введіть прізвище студента: ")
#         for name_student in name_students:
#             if surname in name_student:
#                 ind = name_students.index(name_student)
#                 grade_list = grades_students[ind].split()
#                 print(grade_list)
#                 summary_grades = 0
#                 for i in range(len(grade_list)):
#                     summary_grades += int(grade_list[i])
#                 median_grade = summary_grades / len(grade_list)
#                 print(f"Середній бал: {median_grade}")
#
#     elif action == 6:
#         name_student = input("Введіть прізвище та ім'я студента: ")
#         if name_student in name_students:
#             ind = name_students.index(name_student)
#             name_students.pop(ind)
#             age_students.pop(ind)
#             special_students.pop(ind)
#             grades_students.pop(ind)
#         print(f"Дані щодо студента {name_student} видалено")

# Завдання 4
# import random
#
# words = [
#     "абрикос",
#     "банан",
#     "виноград",
#     "груша",
#     "кавун",
#     "лимон",
#     "мандарин",
#     "персик",
#     "слива",
#     "яблуко",
# ]
#
# guessed_word = random.choice(words)
# print(f"Загадане слово: {guessed_word}")
# length = len(words)
# step = 1
# index = int(length / 2)
# while True:
#     current_word = words[index]
#     print(current_word)
#
#     if current_word == guessed_word:
#         print("Загадане слово знайдено")
#         break
#
#     step += 1
#     delta_index = int(length / 2**step)
#
#     if delta_index == 0:
#         print("Пошук припинено")
#         break
#     if current_word > guessed_word:
#         index -= delta_index
#     else:
#         index += delta_index
#     print(index)

# Завдання 5

# [ІР-адреса] – [дата/час] – "[метод] [URL] [HTTP-версія]" – [статус]

# logs = [
#     '192.168.1.1 – 2025-06-01T12:00:00 – "GET /home HTTP/1.1" – 200 OK',
#     '192.168.1.2 – 2025-06-01T12:01:00 – "POST /login HTTP/1.1" – 403 Forbidden',
#     '192.168.1.3 – 2025-06-01T12:02:00 – "DELETE /user/123 HTTP/1.1" – 200 OK',
#     '192.168.1.4 – 2025-06-01T12:03:00 – "GET /about HTTP/1.1" – 404 Not Found',
#     '192.168.1.1 – 2025-06-01T12:04:00 – "GET /home HTTP/1.1" – 200 OK',
#     '192.168.1.5 – 2025-06-01T12:05:00 – "POST /upload HTTP/1.1" – 500 Int Server Er',
# ]
#
# adresses = []
# dates = []
# methods = []
# statuses = []
# for log in logs:
#     temp_list = log.split(" – ")
#     adresses.append(temp_list[0])
#     dates.append(temp_list[1])
#     methods.append(temp_list[2])
#     statuses.append(temp_list[3])
#
# print(adresses)
# print(dates)
# print(methods)
# print(statuses)
#
# correct_adresses = []
# for i in range(len(adresses)):
#     if adresses[i] not in adresses[i + 1 :]:
#         correct_adresses.append(adresses[i])
# print(correct_adresses)
#
# count_post = 0
# count_get = 0
# count_delete = 0
# for method in methods:
#     method = method.strip('"')
#     temp_list = method.split(" /")
#
#     if temp_list[0] == "POST":
#         count_post += 1
#     elif temp_list[0] == "GET":
#         count_get += 1
#     elif temp_list[0] == "DELETE":
#         count_delete += 1
#
# print(f"Кількість запросів POST: {count_post}")
# print(f"Кількість запросів GET: {count_get}")
# print(f"Кількість запросів DELETE: {count_delete}")
#
# for status in statuses:
#     if status != "200 OK":
#         print(f"Статус з помилкою: {status}")

# Завдання 6
text = input("Введіть слова через пробіл: ")
words = text.split(" ")
print(words)

count_words = len(words)
print(f"Кількість слів: {count_words}")

count_letters = 0
max_word = len(words[0])
min_word = len(words[0])
max_words = []
min_words = []

for word in words:
    length_word = len(word)
    count_letters += length_word

    if length_word > max_word:
        max_word = length_word
        max_words = []
        max_words.append(word)

    elif length_word == max_word:
        if word not in max_words:
            max_words.append(word)

    if length_word < min_word:
        min_word = length_word
        min_words = []
        min_words.append(word)

    elif length_word == min_word:
        if word not in min_words:
            min_words.append(word)

average_word = count_letters / count_words
print(f"Середня довжина слів: {average_word}")
print(f"Мінімальна довжина слова: {min_word}")
print(f"{min_words}")
print(f"Максимальна довжина слова: {max_word}")
print(f"{max_words}")
