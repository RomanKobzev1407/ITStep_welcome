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
import random

words = [
    "абрикос",
    "банан",
    "виноград",
    "груша",
    "кавун",
    "лимон",
    "мандарин",
    "персик",
    "слива",
    "яблуко",
]

guessed_word = random.choice(words)
print(f"Загадане слово: {guessed_word}")
length = len(words)
step = 1
index = int(length / 2)
while True:
    current_word = words[index]
    print(current_word)

    if current_word == guessed_word:
        print("Загадане слово знайдено")
        break

    step += 1
    delta_index = int(length / 2**step)

    if delta_index == 0:
        print("Пошук припинено")
        break
    if current_word > guessed_word:
        index -= delta_index
    else:
        index += delta_index
    print(index)
