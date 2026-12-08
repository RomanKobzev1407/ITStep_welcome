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
def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80
    return result


delivery = calculate_delivery(1500)
print(delivery)
