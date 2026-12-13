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
def square_draw(lenght, symbol, is_full):
    symbol = " " + symbol
    print("--" * lenght)
    for _i in range(lenght - 2):
        if is_full:
            print("| " + symbol * (lenght - 2) + " |")
        else:
            print("| " + "  " * (lenght - 2) + " |")
    print("--" * lenght)


square_draw(5, "*", True)
square_draw(5, "*", False)
