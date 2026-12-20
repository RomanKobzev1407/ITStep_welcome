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
def calculation(value1: float, value2: float, operation="add") -> float:
    if operation == "add":
        return value1 + value2
    elif operation == "diff":
        return value1 - value2
    elif operation == "mult":
        return value1 * value2
    else:
        print("Некоректна операція")


# приклад використання
result = calculation(5, 6, operation="add")
print(result)
result = calculation(5, 6, operation="diff")
print(result)
result = calculation(5, 6, operation="mult")
print(result)
result = calculation(5, 6, operation="djjkjf")
print(result)
