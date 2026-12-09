# Завдання 1
# def quote_print(line1, line2, author):
#     print('"' + line1)
#     print(line2 + '"')
#     print(author)
#
#
# line1 = "Don't let the noise of others' opinions"
# line2 = "drown out your own inner voice."
# author = "Steve Job"
#
# quote_print(line1, line2, author)


# Завдання 2
# def calculate_delivery(order_price):
#     if order_price >= 1000:
#         result = 0
#     else:
#         result = 80
#     return result
#
#
# delivery = calculate_delivery(1500)
# print(delivery)


# Завдання 3
# def get_positive_number(hint_text):
#     while True:
#         number = int(input(hint_text))
#         if number > 0:
#             break
#     return number
#
#
# age = get_positive_number("Введіть ваш вік: ")
# print("Ваш вік:", age)


# Завдання 4
# def calculate_delivery(hint_text):
#     while True:
#         order_price = int(input(hint_text))
#         if order_price <= 0:
#             continue
#         if order_price >= 1000:
#             result = 0
#         else:
#             result = 80
#         break
#     return result
#
#
# delivery = calculate_delivery("Введіть вартість замовлення: ")
# print("Вартість доставки:", delivery)


# Завдання 5
# def line_draw(lenght, symbol, is_horizontality):
#     if is_horizontality:
#         print(symbol * lenght)
#     else:
#         for _i in range(lenght):
#             print(symbol)
#
#
# line_draw(7, "*", True)
# line_draw(5, "|", False)

# Завдання 6
# VIP_TICKET_PRICE = 250.0
# TICKET_PRICE = 150.0
#
#
# def get_positive_number(hint_text):
#     while True:
#         number = int(input(hint_text))
#         if number > 0:
#             break
#         else:
#             print("Некоректна величина")
#     return number
#
#
# def get_interval_number(hint_text, min_value, max_value):
#     while True:
#         number = int(input(hint_text))
#         if number >= min_value and number <= max_value:
#             break
#         else:
#             print("Некоректна величина")
#     return number
#
#
# def get_correct_text(hint_text, variant1, variant2):
#     while True:
#         text = input(hint_text)
#         if text == variant1:
#             result = True
#             break
#         elif text == variant2:
#             result = False
#             break
#         else:
#             print("Некоректний варіант")
#     return result
#
#
# def order_value(count, is_vip):
#     if is_vip:
#         price = count * VIP_TICKET_PRICE
#     else:
#         price = count * TICKET_PRICE
#     if count >= 4:
#         price *= 0.9
#     return price
#
#
# while True:
#     print("Варіанти дій")
#     print("1. Показати ціни на квитки")
#     print("2. Купити квитки")
#     print("3. Вихід ")
#
#     action = get_interval_number("Оберіть свій варіант: ", 1, 3)
#     if action == 3:
#         print("Завершення роботи")
#         break
#
#     elif action == 1:
#         print(f"Вартість VIP квитка - {VIP_TICKET_PRICE}")
#         print(f"Вартість звичайного квитка - {TICKET_PRICE}")
#
#     elif action == 2:
#         count_tickets = get_positive_number("Введіть кількість квитків: ")
#         tickets_kind = get_correct_text(
#             "Який тип квитків необхідно(VIP/NON_VIP)? ", "VIP", "NON_VIP"
#         )
#         summary = order_value(count_tickets, tickets_kind)
#         print(f"Cумарна вартість квитків: {summary}")


# Завдання 7
def is_strong_password(password: str) -> bool:
    if len(password) <= 8:
        return False

    has_digit = any(char.isdigit() for char in password)
    has_alpha = any(char.isalpha() for char in password)

    return has_digit or has_alpha


while True:
    password = input("Введіть пароль: ")

    if is_strong_password(password):
        print("Пароль надійний.")
        break
    else:
        print("Пароль не надійний. Спробуй ще раз.")
        continue
