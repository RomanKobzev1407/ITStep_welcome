# Завдання 1
def show_list(items, heading):
    if not items:
        print("Список порожній")
        return
    print(heading)
    for item in items:
        print("  " + str(item))


# приклад використання
products = ["Молоко", "Хліб", "Яйця", "Сир"]
show_list(products, "Вміст кошика")

show_list([], "Bміст кошика")
