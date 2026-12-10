# Завдання 1
# def show_list(items, heading):
#     if not items:
#         print("Список порожній")
#         return
#     print(heading)
#     for item in items:
#         print("  " + str(item))
#
#
# # приклад використання
# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика")
#
# show_list([], "Bміст кошика")


# Завдання 2
# def find_names(names, letter):
#     correct_names = []
#
#     for name in names:
#         if name.lower().startswith(letter.lower()):
#             correct_names.append(name)
#
#     return correct_names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names, "а")
#
# print(filtered_names)


# Завдання 3
def remove_item(prev_list, item):
    while item in prev_list:
        prev_list.remove(item)
    return


numbers = [1, 2, 3, 4, 5]
remove_item(numbers, 5)
print(numbers)
