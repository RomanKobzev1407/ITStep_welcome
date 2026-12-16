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


def check_forgotten_things(necessary_things=None, packed_things=None) -> list:
    result_list = []
    if necessary_things is not None:
        for thing in necessary_things:
            result_list.append(thing)

    if packed_things is not None:
        for thing in packed_things:
            result_list.remove(thing)

    if len(result_list) > 0:
        print(f"Залишилось спакувати {result_list}")
    else:
        print("Все готово")


travel_list = ["паспорт", "зарядка", "гроші", "сонцезахисний крем", "окуляри"]
packed_list = ["сонцезахисний крем", "окуляри"]

check_forgotten_things(travel_list, packed_list)

check_forgotten_things(travel_list, travel_list)
