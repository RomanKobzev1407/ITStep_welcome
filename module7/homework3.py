# Завдання 1
# def show_greeting(name="Роман") -> None:
#     if not name.isalpha():
#         print("Ім'я повинне складатися з літер")
#         return
#
#     print(f"You are welcome, {name}")
#     return
#
#
# # приклад використання
# show_greeting()
# show_greeting(name="David")


# Завдання 2
# def calculation(value1: float, value2: float, operation="add") -> float:
#     if operation == "add":
#         return value1 + value2
#     elif operation == "diff":
#         return value1 - value2
#     elif operation == "mult":
#         return value1 * value2
#     else:
#         print("Некоректна операція")
#
#
# # приклад використання
# result = calculation(5, 6, operation="add")
# print(result)
# result = calculation(5, 6, operation="diff")
# print(result)
# result = calculation(5, 6, operation="mult")
# print(result)
# result = calculation(5, 6, operation="djjkjf")
# print(result)

# Завдання 3


def generate_invitation(holiday_name="", guest_list: list = None) -> None:
    if holiday_name == "":
        print("Немає назви свята")
        return

    guests = []
    if guest_list is not None:
        for guest in guest_list:
            guests.append(guest)
    else:
        print("No guests")
        return

    for guest in guests:
        print(f"{guest}, you are invited to {holiday_name}")


# приклад використання
generate_invitation()
generate_invitation(holiday_name="Christmas")
generate_invitation(holiday_name="New Year", guest_list=["David", "Sofia", "Lucas"])
