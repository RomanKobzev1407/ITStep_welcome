# Завдання 1
# def describe_product(name, price, currency="грн", available=True):
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")
#
#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")
#
#
# ## ноутбук 25_000 грн, є в наявності
# describe_product("ноутбук", 25000, "грн", True)
# # використати значення за замовчуванням
# describe_product("ноутбук", 25000)
# # вказати валюту та наявність товару явно як параметри функції(позиційні параметри)
# describe_product("ноутбук", 25000, "грн", True)
# # вказати всі 4 параметри функції як іменні в довільному порядку
# describe_product(name="ноутбук", available=True, price=25000, currency="грн")
#
# ## лампа 21.50 usd немає в наявності
# describe_product("лампа", 21.50, "usd", False)
# # вказати валюту та наявність товару явно як параметри функції(позиційні параметри)
# describe_product("лампа", 21.50, "usd", False)
# # вказати всі 4 параметри функції як іменні в довільному порядку
# describe_product(name="лампа", available=False, price=21.50, currency="usd")


# Завдання 2
# def order_drink(
#     name: str, size: str, sugar: int, milk_kind="без молока", place=False
# ) -> None:
#     print(name)
#     print(" " * 5 + size + "розмір")
#
#     if milk_kind == "без молока":
#         milk_part = milk_kind
#     else:
#         milk_part = milk_kind + " молоко"
#
#     if sugar == 0:
#         sugar_part = "без цукру"
#     else:
#         sugar_part = str(sugar) + " ложки цукру"
#
#     print(" " * 5 + milk_part, sugar_part, sep=", ")
#
#     if place:
#         print(" " * 5 + "з собою")
#     else:
#         print(" " * 5 + "в закладі")
#
#
# order_drink(name="Лате", size="середній ", sugar=2, milk_kind="вівсяне ", place=True)
# order_drink(
#     name="Капучино", size="великий ", sugar=0, milk_kind="без молока", place=False
# )


# Завдання 3
# def travel_bag(
#     days: int,
#     season="літо",
#     main_things=None,
#     add_things=None,
# ) -> list:
#     result_list = ["паспорт", "зарядка", "гроші"]
#     summer_things = ["сонцезахисний крем", "окуляри"]
#     autumn_things = ["дощовик"]
#     winter_things = ["шапка", "рукавиці"]
#
#     if main_things is not None:
#         for thing in main_things:
#             result_list.append(thing)
#
#     if season == "зима":
#         for thing in winter_things:
#             result_list.append(thing)
#     elif season == "осінь":
#         for thing in autumn_things:
#             result_list.append(thing)
#     else:
#         for thing in summer_things:
#             result_list.append(thing)
#
#     if days > 7:
#         result_list.append("додатковий одяг")
#
#     if add_things is not None:
#         for thing in add_things:
#             result_list.append(thing)
#
#     return result_list
#
#
# travel_list = travel_bag(days=8, season="зима", add_things=["санки", "лижі"])
# print(travel_list)
# travel_list = travel_bag(days=7, season="зима", add_things=["санки"])
# print(travel_list)
#
# travel_list = travel_bag(days=8, season="літо", add_things=["самокат", "ласти"])
# print(travel_list)
# travel_list = travel_bag(days=7, season="літо", add_things=["велосипед"])
# print(travel_list)

# Завдання 4
# def check_forgotten_things(necessary_things=None, packed_things=None) -> list:
#     result_list = []
#     if necessary_things is not None:
#         for thing in necessary_things:
#             result_list.append(thing)
#
#     if packed_things is not None:
#         for thing in packed_things:
#             result_list.remove(thing)
#
#     if len(result_list) > 0:
#         print(f"Залишилось спакувати {result_list}")
#     else:
#         print("Все готово")
#
#      return result_list
#
#
# travel_list = ["паспорт", "зарядка", "гроші", "сонцезахисний крем", "окуляри"]
# packed_list = ["сонцезахисний крем", "окуляри"]
#
# check_forgotten_things(travel_list, packed_list)
#
# check_forgotten_things(travel_list, travel_list)


# Завдання 5
def travel_bag(
    days: int,
    season="літо",
    main_things=None,
    add_things=None,
) -> list:
    result_list = ["паспорт", "зарядка", "гроші"]
    summer_things = ["сонцезахисний крем", "окуляри"]
    autumn_things = ["дощовик"]
    winter_things = ["шапка", "рукавиці"]

    if main_things is not None:
        for thing in main_things:
            result_list.append(thing)

    if season == "зима":
        for thing in winter_things:
            result_list.append(thing)
    elif season == "осінь":
        for thing in autumn_things:
            result_list.append(thing)
    else:
        for thing in summer_things:
            result_list.append(thing)

    if days > 7:
        result_list.append("додатковий одяг")

    if add_things is not None:
        for thing in add_things:
            result_list.append(thing)

    return result_list


def check_forgotten_things(necessary_things=None, packed_things=None) -> list:
    result_list = []

    if necessary_things is not None:
        for item in necessary_things:
            result_list.append(item)

    if packed_things is not None:
        for item in packed_things:
            if item in result_list:
                result_list.remove(item)

    if len(result_list) > 0:
        print(f"Залишилось спакувати {result_list}")
    else:
        print("Все готово")

    return result_list


def get_user_list(hint_text) -> list:
    user_list = []
    text = input(hint_text)
    text.strip()
    temp_list = text.split(", ")

    for item in temp_list:
        user_list.append(item)

    return user_list


def get_positive_answer(hint_text, variant_list) -> bool:
    text = input(hint_text)
    if text in variant_list:
        return True
    else:
        return False


def main():
    positive_list = ["yes", "y", "так", "т"]
    days = int(input("Введіть кількість днів у подорожі: "))
    season = input("Введіть пору року під час подорожі: ")
    answer = get_positive_answer(
        "Чи бажаєте вказати список необхідних речей? ", positive_list
    )
    if answer:
        things_list = get_user_list("Введіть список речей (через кому з пробілом): ")
        travel_list = travel_bag(days=days, season=season, add_things=things_list)
    else:
        travel_list = travel_bag(days=days, season=season)

    print(f"Поточний список речей {travel_list}")

    answer = get_positive_answer("Чи бажаєте ще взяти інші речі? ", positive_list)
    if answer:
        temp_list = get_user_list("Введіть список речей (через кому з пробілом): ")
        for item in temp_list:
            things_list.append(item)
        travel_list = travel_bag(days=days, season=season, add_things=things_list)

    print(f"Поточний список речей {travel_list}")

    packed_list = get_user_list(
        "Введіть список спакованих речей (через кому з пробілом):"
    )
    check_forgotten_things(travel_list, packed_list)


if __name__ == "__main__":
    main()
