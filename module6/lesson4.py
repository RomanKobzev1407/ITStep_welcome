# Завдання 1
# colors = ["black", "yellow", "blue"]
# for color in colors:
#     print(color)
#
# for color in colors:
#     if color[0] == "b":
#         print(color)
#
# for color in colors:
#     if len(color) > 5:
#         print(color)
#
# colors.append("red")
# colors.append("green")
# colors.append("purple")
# print(colors)
#
# upper_colors = []
# for color in colors:
#     upper_colors.append(color.upper())
# print(upper_colors)
#
# if "blue" in colors:
#   colors.remove("blue")
# print(colors)
#
# colors.sort()
# print(colors)
#
# for index in range(len(colors)):
#     print(f"{index + 1}. {colors[index]}")

# Завдання 2
# text = input("Введіть слова через пробіл: ")
# words = text.split(" ")
# print(words)
# for i in range(len(words)):
#     words[i] = "**" + words[i] + "**"
# print(words)
# new_text = ", ".join(words)
# print(new_text)

# Завдання 3
# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
#
# product = input("Введіть назву товару: ")
#
# if product in products:
#     idx = products.index(product)
#     price = prices[idx]
#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")

# Завдання 4
# shop_items = ["хліб", "молоко", "сир", "яблука", "кава"]
# shop_prices = [20.5, 28.0, 120.0, 45.3, 89.9]
#
# max_items = len(shop_items)
# user_items = []
# user_counts = []
#
# while True:
#     print("Доступні товари з цінами")
#     for i in range(len(shop_items)):
#         print(f"{shop_items[i]} {shop_prices[i]}")
#
#     print("Варіанти дій")
#     print("1. Додати товар до кошика")
#     print("2. Видалити товар з кошика")
#     print("3. Вивести загальну ціну")
#     print("4. Очистити кошик")
#     print("5. Добавити новий товар у магазин")
#     print("6. Вихід")
#
#     action = int(input("Виберіть один з варіантів: "))
#     if action < 1 or action > 6:
#         print("Неправильна дія")
#         continue
#
#     if action == 6:
#         print("Завершення покупок")
#         break
#
#     if action == 1:
#         user_items.append(0)
#         user_counts.append(0)
#
#         user_item = input("Введіть назву товару: ")
#         if user_item in shop_items:
#             idx = shop_items.index(user_item)
#             price = shop_prices[idx]
#             print(f"Ціна товару {user_items}: {price} грн")
#         else:
#             print("Такого товару немає в списку.")
#             continue
#
#         user_items[-1] = user_item
#         count_item = int(input("Введіть кількість: "))
#         user_counts[-1] = count_item
#
#         print(f"Товар {user_item} додано у кошик")
#         print(f"{user_items = }")
#         print(f"{user_counts = }")
#
#     elif action == 2:
#         user_item = input("Введіть назву товару у кошику: ")
#         if user_item in shop_items:
#             idx = shop_items.index(user_item)
#             user_items.pop(idx)
#             user_counts.pop(idx)
#             print(f"Товар {user_item} видалено з кошику")
#             print(f"{user_items = }")
#             print(f"{user_counts = }")
#         else:
#             print("Такого товару немає в списку.")
#             continue
#
#     elif action == 3:
#         summary = 0
#         for k in range(len(user_counts)):
#             product = user_items[k]
#             if product in shop_items:
#                 idx = shop_items.index(product)
#             summary += user_counts[k] * shop_prices[idx]
#
#         print(f"Загальна вартість товарів у кошику: {summary}")
#
#     elif action == 4:
#         user_items = []
#         user_counts = []
#         print("Товари з кошику видалені")
#         print(f"{user_items = }")
#         print(f"{user_counts = }")
#
#     elif action == 5:
#         new_item = input("Введіть назву нового товару: ")
#         new_price = float(input("Введіть вартість нового товару: "))
#
#         shop_items.append(new_item)
#         shop_prices.append(new_price)
#
#         print("Тепер доступні товари з цінами")
#         for i in range(len(shop_items)):
#             print(f"{shop_items[i]} {shop_prices[i]}")

# Завдання 5
# import random
#
# # назви статів
# STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]
# print(STAT_NAMES)
# # значення статів, на початку 0
# stats = [0] * len(STAT_NAMES)
#
# # назва стату для підвищення
# chosen_stat = input("\nОберіть характеристику для покращення: ")
#
# # випадкове число від 5 до 10
# bonus = random.randint(5, 10)
#
# if chosen_stat in STAT_NAMES:
#     idx = STAT_NAMES.index(chosen_stat)
#     stats[idx] += bonus
# print("Нові харастеристики: ")
# for i in range(len(STAT_NAMES)):
#     print(STAT_NAMES[i] + ": " + str(stats[i]))

# Завдання 6
STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]
print(STAT_NAMES)
# значення статів, на початку 0
stats = [50] * len(STAT_NAMES)


fireball = [12, 15, 28, 10, 5]
lightning = [7, 13, 15, 30, 10]
silence = [23, 10, 12, 7, 18]
while True:
    print("Варіанти дій")
    print("1. Подивитися свої стати")
    print("2. Збільшити значення стату")
    print("3. Переглянути список скілів")
    print("4. Переглянути кількість потрібних статів")
    print("5. Застосувати скіл")
    print("6. Вихід")
    action = int(input("Виберіть один з варіантів: "))
    if action < 1 or action > 6:
        print("Неправильна дія")
        continue

    if action == 6:
        print("Завершення покупок")
        break

    if action == 1:
        print("Поточні харастеристики: ")
        for i in range(len(STAT_NAMES)):
            print(STAT_NAMES[i] + ": " + str(stats[i]))

    elif action == 2:
        # назва стату для підвищення
        chosen_stat = input("\nОберіть характеристику для покращення: ")
        bonus = int(input("Введіть величину приросту: "))
        if chosen_stat in STAT_NAMES:
            idx = STAT_NAMES.index(chosen_stat)
            stats[idx] += bonus

        print("Нові харастеристики: ")
        for i in range(len(STAT_NAMES)):
            print(STAT_NAMES[i] + ": " + str(stats[i]))

    elif action == 3:
        print("Список скилів: ")
        print("1. fireball")
        print("2. lighting")
        print("3. silence")

    elif action == 4:
        skill = input("Введіть назву скілу: ")
        if skill == "fireball":
            for i in range(len(STAT_NAMES)):
                print(STAT_NAMES[i] + ": " + str(fireball[i]))
        elif skill == "lighting":
            for i in range(len(STAT_NAMES)):
                print(STAT_NAMES[i] + ": " + str(lightning[i]))
        elif skill == "silence":
            for i in range(len(STAT_NAMES)):
                print(STAT_NAMES[i] + ": " + str(silence[i]))
        else:
            print("Неправильна назва скілу")
            continue

    elif action == 5:
        skill = input("Введіть назву скілу: ")
        if skill == "fireball":
            for i in range(len(STAT_NAMES)):
                if stats[i] < fireball[i]:
                    print(f"Недостатній рівень стату {STAT_NAMES[i]}")
                    continue
                else:
                    stats[i] -= fireball[i]
            print("Скіл застосованно")
        elif skill == "lightning":
            for i in range(len(STAT_NAMES)):
                if stats[i] < lightning[i]:
                    print(f"Недостатній рівень стату {STAT_NAMES[i]}")
                    continue
                else:
                    stats[i] -= lightning[i]
            print("Скіл застосованно")
        elif skill == "silence":
            for i in range(len(STAT_NAMES)):
                if stats[i] < silence[i]:
                    print(f"Недостатній рівень стату {STAT_NAMES[i]}")
                    continue
                else:
                    stats[i] -= silence[i]
            print("Скіл застосованно")
        else:
            print("Неправильна назва скілу")
            continue
