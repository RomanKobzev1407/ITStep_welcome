def show_actions():
    print("Варіанти дій")
    print("1. Показати всі витрати")
    print("2. Додати нову витрату")
    print("3. Показати найбільшу витрату")
    print("4. Показати відсоток витрат більших за певне число")
    print("5. Вихід")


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


def show_all_costs(costs_list):
    length_cost = len(costs_list)
    if length_cost == 0:
        print("Список порожній")
    else:
        for i in range(len(costs_list)):
            print(f"{i + 1}. {costs_list[i]}")


def add_cost(hint_text, costs_list):
    new_cost = get_positive_number(hint_text)
    costs_list.append(new_cost)


def find_max(costs_list):
    max_cost = max(costs_list)
    return max_cost


def show_percent_level(costs_list, level):
    length_cost = len(costs_list)
    count_costs = 0
    for i in range(length_cost):
        if costs_list[i] > level:
            count_costs += 1
    percent_costs = 100 * count_costs / length_cost
    return percent_costs


costs_list = []
while True:
    show_actions()
    action = get_interval_number("Оберіть свій варіант ", 1, 5)
    if action == 5:
        print("Завершення роботи")
        break

    if action == 1:
        show_all_costs(costs_list)
    elif action == 2:
        add_cost("Введіть суму нової витрати ", costs_list)
    elif action == 3:
        max_cost = find_max(costs_list)
        print(f"Максимальною витратою є {max_cost}")
    elif action == 4:
        level = get_positive_number("Введіть порогову величину витрат ")
        percent_costs = show_percent_level(costs_list, level)
        print(percent_costs)
