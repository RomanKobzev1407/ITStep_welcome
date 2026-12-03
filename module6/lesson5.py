# Завдання 1
bad_names = [
    " іванов пЕТРО",
    "сидорЕНКО марія ",
    " Коваленко    АНДРІЙ",
    " мИХАЙЛЕНКО оЛЕНА   ",
]
corrected_names = []

for i in range(len(bad_names)):
    bad_names[i] = bad_names[i].lower()
    bad_names[i] = bad_names[i].strip()
    string_list = bad_names[i].split()
    bad_names[i] = " ".join(string_list)
    bad_names[i] = bad_names[i].title()
    corrected_names.append(bad_names[i])
print(corrected_names)

# має бути
# corrected_names = [
#     "Іванов Петро",
#     "Сидоренко Марія",
#     "Коваленко Андрій",
#     "Михайленко Олена",
# ]
