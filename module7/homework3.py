# Завдання 1
def show_greeting(name="Роман") -> None:
    if not name.isalpha():
        print("Ім'я повинне складатися з літер")
        return

    print(f"You are welcome, {name}")
    return


# приклад використання
show_greeting()
show_greeting(name="David")
