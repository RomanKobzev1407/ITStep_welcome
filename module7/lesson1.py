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
def line_draw(lenght, symbol, is_horizontality):
    if is_horizontality:
        print(symbol * lenght)
    else:
        for _i in range(lenght):
            print(symbol)


line_draw(7, "*", True)
line_draw(5, "|", False)
