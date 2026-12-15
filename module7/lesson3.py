# Завдання 1
def describe_product(name, price, currency="грн", available=True):
    print(f"Товар: {name}")
    print(f"Ціна: {price} {currency}")

    if available:
        print("Наявність: є в наявності")
    else:
        print("Наявність: немає в наявності")


## ноутбук 25_000 грн, є в наявності
describe_product("ноутбук", 25000, "грн", True)
# використати значення за замовчуванням
describe_product("ноутбук", 25000)
# вказати валюту та наявність товару явно як параметри функції(позиційні параметри)
describe_product("ноутбук", 25000, "грн", True)
# вказати всі 4 параметри функції як іменні в довільному порядку
describe_product(name="ноутбук", available=True, price=25000, currency="грн")

## лампа 21.50 usd немає в наявності
describe_product("лампа", 21.50, "usd", False)
# вказати валюту та наявність товару явно як параметри функції(позиційні параметри)
describe_product("лампа", 21.50, "usd", False)
# вказати всі 4 параметри функції як іменні в довільному порядку
describe_product(name="лампа", available=False, price=21.50, currency="usd")
