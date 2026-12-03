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
bad_passwords = [
    "1234 5678 9012 3456",  # ОК
    " 4444-3333-2222-1111",  # OK
    "abcd efgh ijkl mnop",  # wrong
    "000011112222333",  # wrong(15 цифр)
    "9999-8888-7777-6666",  # OK
    "1111 2222 3333 4444 extra",  # wrong(є літери)
    "5555-6666-7777-8888",  # OK
]

hidden_passwords = []
temp_string = []
for bad_password in bad_passwords:
    string_list = bad_password.split()
    bad_password = "".join(string_list)

    string_list = bad_password.split("-")
    bad_password = "".join(string_list)

    if bad_password.isdigit() and len(bad_password) == 16:
        bad_password = bad_password[:4] + "*" * 8 + bad_password[-4:]
        hidden_passwords.append(bad_password)

print(hidden_passwords)
