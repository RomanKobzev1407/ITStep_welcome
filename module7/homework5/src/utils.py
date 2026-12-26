from src import config


def get_interval_number(hint_text: str, min_value: int, max_value: int) -> int:
    """Запитує у користувача ціле число в заданому діапазоні та повертає його.

    Функція працює в нескінченному циклі, поки користувач не введе коректне
    ціле число `n`, яке задовольняє умові `min_value <= n <= max_value`.
    У разі некоректного вводу виводить повідомлення в консоль і повторює запит.

    Args:
        hint_text (str): Текст-підказка, який передається у `input()` під час
            кожного запиту значення.
        min_value (int): Нижня межа допустимого інтервалу (включно).
        max_value (int): Верхня межа допустимого інтервалу (включно).

    Returns:
        int: Перше введене користувачем ціле число в межах від `min_value`
            до `max_value` включно.

    Side Effects:
        Виводить повідомлення про помилки у стандартний вивід (`print`):
          - `"Повинно бути число"` — якщо рядок не складається лише з цифр
            (`not text.isdigit()`).
          - `"Некоректна величина"` — якщо число виходить за межі
            `[min_value, max_value]`.
    """
    while True:
        if min_value > max_value:
            print("Некоректно вказаний інтервал")
            continue
        text = input(hint_text)
        if not text.isdigit():
            print("Повинно бути число")
            continue
        num = int(text)
        if num >= min_value and num <= max_value:
            return num
        else:
            print("Некоректна величина")


def create_game_field() -> list:
    """Створює двовимірне ігрове поле, виводить його у консоль і повертає.

    Формує список рядків довжиною `SIZE_ROW`, кожен з яких є списком
    довжиною `SIZE_COL`, заповненим значенням `EMPTY_SYMBOL`. Використовує
    окремі списки для кожного рядка, щоб зміна одного елемента не впливала
    на інші рядки.

    Returns:
        list: Двовимірний список (`list[list]`) розміром `SIZE_ROW` на `SIZE_COL`,
            заповнений `EMPTY_SYMBOL`.

    """
    game_field = []
    for _ in range(config.SIZE_ROW):
        row = []
        for _ in range(config.SIZE_COL):
            row.append(config.EMPTY_SYMBOL)
        game_field.append(row)

    # print(game_field)
    return game_field


def show_game_field(field_list: list = None) -> None:
    """Виводить передане поле по рядках.

    Якщо `field_list` дорівнює `None`, то виводить повідомлення "Список порожній".
    Інакше виводить порядково переданий список.

    Args:
        field_list (list, optional): Вхідна послідовність або список рядків
            ігрового поля. Якщо передано `None`, список `field_list` залишається
            порожнім. За замовчуванням `None`.

    Returns:
        Функція нічого не повертає

    Side Effects:
        * Виводить елементи `field_list[0 ... SIZE_ROW - 1]` у стандартний
          вивід через `print(...)`.
    """
    if field_list is None:
        print("Список порожній")
        return

    for i in range(config.SIZE_ROW):
        print(field_list[i])
    return
