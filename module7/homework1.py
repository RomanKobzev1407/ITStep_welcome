# Завдання 1
# def quote_print(line1, line2, author):
#     print('"' + line1)
#     print(line2 + '"')
#     print(" " * 25 + author)
#
#
# line1 = "Don't compare yourself with anyone in this world…"
# line2 = "if you do so, you are insulting yourself."
# author = "Bill Gates"
#
# quote_print(line1, line2, author)


# Завдання 2
# def square_draw(lenght, symbol, is_full):
#     symbol = " " + symbol
#     print("--" * lenght)
#     for _i in range(lenght - 2):
#         if is_full:
#             print("| " + symbol * (lenght - 2) + " |")
#         else:
#             print("| " + "  " * (lenght - 2) + " |")
#     print("--" * lenght)
#
#
# square_draw(5, "*", True)
# square_draw(5, "*", False)

# Завдання 3
COFFEE_NAMES = ["Еспресо", "Американо", "Капучино", "Латте"]
COFFEE_PRICES = [60, 75, 90, 100]


def get_positive_number(hint_text):
    while True:
        number = int(input(hint_text))
        if number > 0:
            break
        else:
            print("Некоректна величина")
    return number


def get_interval_number(hint_text, min_value, max_value):
    while True:
        number = int(input(hint_text))
        if number >= min_value and number <= max_value:
            break
        else:
            print("Некоректна величина")
    return number


def get_correct_text(hint_text, correct_list):
    while True:
        text = input(hint_text)
        if text in correct_list:
            # ind = correct_list.index(text)
            break
        else:
            print("Некоректний варіант")
    return text


def order_value(name, count, variant_list, prices_list):
    ind = variant_list.index(name)
    price = prices_list[ind]
    result = count * price
    return result


def show_menu(variant_list, prices_list):
    print("Актуальне меню")
    for i in range(len(variant_list)):
        print(variant_list[i] + " - " + str(prices_list[i]))


while True:
    print("Варіанти дій")
    print("1. показати меню")
    print("2. замовити каву")
    print("3. вихід ")

    action = get_interval_number("Оберіть свій варіант ", 1, 3)
    if action == 3:
        print("Завершення роботи")
        break

    if action == 1:
        show_menu(COFFEE_NAMES, COFFEE_PRICES)

    elif action == 2:
        coffee_kind = get_correct_text("Введіть назву кави: ", COFFEE_NAMES)
        count_coffee = get_positive_number("Введіть кількість чашок: ")
        order_price = order_value(
            coffee_kind, count_coffee, COFFEE_NAMES, COFFEE_PRICES
        )

        print(f"Вартість замовлення: {order_price}")
