def get_interval_number(hint_text: str, min_value: int, max_value: int) -> int:
    """Запитує у користувача ціле число в заданому діапазоні та повертає його.

    Функція працює в нескінченному циклі, поки користувач не введе коректне
    ціле число `n`, яке задовольняє умову `min_value <= n <= max_value`.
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
        * Зчитує дані зі стандартного вводу (`input`).
        * Виводить повідомлення про помилки у стандартний вивід (`print`):
          - `"Повинно бути число"` — якщо рядок не складається лише з цифр
            (`not text.isdigit()`).
          - `"Некоректна величина"` — якщо число виходить за межі
            `[min_value, max_value]`.
    """
    while True:
        text = input(hint_text)
        if not text.isdigit():
            print("Повинно бути число")
            continue
        num = int(text)
        if num >= min_value and num <= max_value:
            return num
        else:
            print("Некоректна величина")


def create_game_field(size_row: int = 3, size_col: int = 3, symbol: str = ".") -> list:
    """Створює двовимірне ігрове поле, виводить його у консоль і повертає.

    Формує список рядків довжиною `size_row`, кожен з яких є списком
    довжиною `size_col`, заповненим значенням `symbol`. Використовує
    окремі списки для кожного рядка, щоб зміна одного елемента не впливала
    на інші рядки.

    Args:
        size_row (int, optional): Кількість рядків ігрового поля.
            За замовчуванням `3`.
        size_col (int, optional): Кількість стовпців у кожному рядку.
            За замовчуванням `3`.
        symbol (str, optional): Значення або символ, яким заповнюється
            кожна клітинка поля. За замовчуванням `"."`.

    Returns:
        list: Двовимірний список (`list[list]`) розміром `size_row` на `size_col`,
            заповнений `symbol`.

    Side Effects:
        * Виводить сформований список `game_field` у стандартний вивід
          через `print(game_field)`.
    """
    game_field = []
    for _i in range(size_row):
        row = []
        for _j in range(size_col):
            row.append(symbol)
        game_field.append(row)
    print(game_field)
    return game_field


def show_game_field(
    field_list: list = None, size_row: int = 3, size_col: int = 3
) -> list:
    """Копіює передане поле, виводить перші `size_row` рядків у консоль
    і повертає список.

    Якщо `field_list` не дорівнює `None`, додає його елементи до нового
    списку `game_field`, після чого в циклі виводить `game_field[i]` для `i`
    від `0` до `size_row - 1` та повертає `game_field`.

    Args:
        field_list (list, optional): Вхідна послідовність або список рядків
            ігрового поля. Якщо передано `None`, список `game_field` залишається
            порожнім. За замовчуванням `None`.
        size_row (int, optional): Кількість рядків, які функція намагається
            вивести у консоль. За замовчуванням `3`.
        size_col (int, optional): Очікувана кількість стовпців. У поточній
            реалізації параметр приймається, але безпосередньо не використовується.
            За замовчуванням `3`.

    Returns:
        list: Новий список `game_field`, сформований з елементів `field_list`
            (або порожній список `[]`, якщо `field_list` дорівнює `None`).

    Raises:
        IndexError: Виникає, якщо `size_row` перевищує довжину `game_field`
            (зокрема коли `field_list` є `None` і `size_row` більше 0).

    Side Effects:
        * Виводить елементи `game_field[0 ... size_row - 1]` у стандартний
          вивід через `print(...)`.
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)

    for i in range(size_row):
        print(game_field[i])
    return game_field


def change_game_field(field_list: list = None) -> list:
    """Оновлює одну вільну клітинку ігрового поля на символ гравця та повертає поле.

    Копіює елементи `field_list` у новий список `game_field`, після чого у
    циклі запитує координати клітинки (рядок і стовпець у межах `1..3`) через
    `get_interval_number`. Якщо обрана клітинка вже містить `"X"` або `"0"`,
    виводить повідомлення та просить обрати іншу. Інакше запитує номер гравця
    (`1` або `2`), ставить `"X"` (для гравця `1`) або `"0"` (для гравця `2`),
    виводить оновлений список у консоль і повертає його.

    Args:
        field_list (list, optional): Двовимірний список або послідовність рядків
            ігрового поля (очікується розмір щонайменше 3x3). Якщо передано
            `None`, `game_field` залишається порожнім. За замовчуванням `None`.

    Returns:
        list: Оновлений список рядків `game_field` після запису одного ходу.

    Raises:
        IndexError: Виникає, якщо `game_field` порожній (`field_list` є `None`)
            або має менше рядків чи стовпців, ніж обрані індекси `0..2`.
        NameError: Виникає, якщо функція `get_interval_number` не імпортована
            або не визначена в поточній області видимості.

    Side Effects:
        * Викликає `get_interval_number` (зчитує дані через `input` і виводить
          підказки/помилки вводу).
        * Виводить `"Це поле вже використано"` через `print`, якщо клітинка
          зайнята символом `"X"` або `"0"`.
        * Виводить оновлений список `game_field` через `print(game_field)`.
        * Змінює вкладений список-рядок на місці
        (`game_field[ind_row][ind_col] = symbol`),
          оскільки `game_field` містить ті самі посилання на рядки, що й `field_list`.
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)

    while True:
        ind_row = get_interval_number("Введіть номер строки (1-3): ", 1, 3) - 1
        ind_col = get_interval_number("Введіть номер колонки (1-3): ", 1, 3) - 1
        field_symbol = game_field[ind_row][ind_col]
        if field_symbol == "X" or field_symbol == "0":
            print("Це поле вже використано")
            continue

        player_num = get_interval_number("Введіть номер гравця (1 або 2): ", 1, 2)
        if player_num == 1:
            symbol = "X"
        else:
            symbol = "0"

        game_field[ind_row][ind_col] = symbol
        print(game_field)
        return game_field


def check_winner(
    field_list: list = None,
    size_row: int = 3,
    size_col: int = 3,
) -> bool:
    """Перевіряє, чи є переможець на ігровому полі, виводить результат
    і повертає `bool`.

    Копіює елементи `field_list` у `game_field` та послідовно перевіряє наявність
    однакового символу перемоги (`"X"` — гравець `1`, `"0"` — гравець `2`) у:
    1. кожному рядку довжини `size_col`;
    2. кожній колонці висоти `size_row`;
    3. головній діагоналі (з верхнього лівого кута);
    4. побічній діагоналі (з нижнього лівого кута).

    При виявленні заповненої лінії виводить повідомлення у консоль та одразу
    повертає `True`. Якщо переможця не знайдено, повертає `False`.

    Args:
        field_list (list, optional): Двовимірний список або послідовність рядків
            ігрового поля. За замовчуванням `None`.
        size_row (int, optional): Кількість рядків ігрового поля.
            За замовчуванням `3`.
        size_col (int, optional): Кількість стовпців ігрового поля.
            За замовчуванням `3`.

    Returns:
        bool: `True`, якщо знайдено повний виграшний рядок, колонку або
            діагональ із символів `"X"` чи `"0"`; інакше `False`.

    Raises:
        IndexError: Виникає, якщо `game_field` порожній (`field_list` є `None`)
            або фактичні розміри поля менші за `size_row` чи `size_col`
            (зокрема під час перевірки діагоналей, де припускається квадратність
            у межах `size_row`).

    Side Effects:
        * Виводить у стандартний вивід (`print`) інформацію про заповнену
          лінію та переможця (`1` для `"X"`, `2` для `"0"`), якщо умову
          перемоги виконано.
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)

    for i in range(size_row):
        symbol = game_field[i][0]
        if symbol == "X" or symbol == "0":
            is_check_row = True
            for j in range(1, size_col):
                if not game_field[i][j] == symbol:
                    is_check_row = False
                    break
            if is_check_row:
                if symbol == "X":
                    winner = 1
                else:
                    winner = 2
                print(f"Заповнений рядок {i + 1}. Переміг гравець {winner}")
                return True

    for j in range(size_col):
        symbol = game_field[0][j]
        if symbol == "X" or symbol == "0":
            is_check_col = True
            for i in range(1, size_row):
                if not game_field[i][j] == symbol:
                    is_check_col = False
                    break
            if is_check_col:
                if symbol == "X":
                    winner = 1
                else:
                    winner = 2
                print(f"Заповнена колонка {j + 1}. Переміг гравець {winner}")
                return True

    symbol = game_field[0][0]
    if symbol == "X" or symbol == "0":
        is_check_diag = True
        for i in range(size_row):
            if not game_field[i][i] == symbol:
                is_check_diag = False
                break
        if is_check_diag:
            if symbol == "X":
                winner = 1
            else:
                winner = 2
            print(f"Заповнена діагональ 1. Переміг гравець {winner}")
            return True

    symbol = game_field[size_row - 1][0]
    if symbol == "X" or symbol == "0":
        is_check_diag = True
        for i in range(size_row):
            if not game_field[size_row - 1 - i][i] == symbol:
                is_check_diag = False
                break
        if is_check_diag:
            if symbol == "X":
                winner = 1
            else:
                winner = 2
            print(f"Заповнена діагональ 2. Переміг гравець {winner}")
            return True

    return False


def check_game_over(
    field_list: list = None, size_row: int = 3, size_col: int = 3
) -> bool:
    """Перевіряє, чи заповнені всі клітинки ігрового поля символами `"X"` або `"0"`.

    Копіює елементи `field_list` у `game_field`, починає підрахунок вільних
    клітинок із `size_row * size_col` і зменшує лічильник на `1` за кожну
    клітинку в межах `size_row` × `size_col`, яка містить `"X"` або `"0"`.
    Якщо вільних місць не залишилося (`count_symbol == 0`), виводить
    повідомлення та повертає `True`; інакше повертає `False`.

    Args:
        field_list (list, optional): Двовимірний список або послідовність рядків
            ігрового поля. За замовчуванням `None`.
        size_row (int, optional): Кількість рядків ігрового поля для перевірки.
            За замовчуванням `3`.
        size_col (int, optional): Кількість стовпців у кожному рядку для
            перевірки. За замовчуванням `3`.

    Returns:
        bool: `True`, якщо всі `size_row * size_col` клітинок містять `"X"`
            або `"0"` (вільних місць немає); `False`, якщо хоча б одна клітинка
            не містить ці символи.

    Raises:
        IndexError: Виникає, якщо `game_field` порожній (`field_list` є `None`)
            або фактична кількість рядків чи стовпців менша за `size_row` чи
            `size_col`.

    Side Effects:
        * Виводить `"Вільних місць немає."` у стандартний вивід (`print`),
          якщо `count_symbol == 0`.
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)

    count_symbol = size_row * size_col
    for i in range(size_row):
        for j in range(size_col):
            if game_field[i][j] == "X" or game_field[i][j] == "0":
                count_symbol -= 1

    if count_symbol == 0:
        print("Вільних місць немає.")
        return True
    else:
        return False


def main():
    """Запускає основний цикл консольної гри «Хрестики-нулики» (3x3).

    Створює початкове ігрове поле через `create_game_field()`, виводить його
    за допомогою `show_game_field()`, а потім у циклі `while True` виконує хід
    гравця (`change_game_field`), оновлює відображення поля та перевіряє умови
    завершення гри (`check_winner` і `check_game_over`). Після виходу з циклу
    виводить повідомлення `"Гру завершено."`.

    Returns:
        None: Функція нічого не повертає.

    Raises:
        NameError: Виникає, якщо одна з допоміжних функцій
            (`create_game_field`, `show_game_field`, `change_game_field`,
            `check_winner`, `check_game_over`) не визначена або не імпортована
            в поточній області видимості.

    Side Effects:
        * Зчитує дані користувача та виводить проміжні стани й повідомлення
          у консоль через викликані допоміжні функції.
        * Виводить `"Гру завершено."` у стандартний вивід (`print`) після
          завершення ігрового циклу.
    """
    game_field = create_game_field()
    show_game_field(game_field)

    while True:
        game_field = change_game_field(game_field)
        show_game_field(game_field)

        is_winner = check_winner(game_field)
        if is_winner:
            break

        is_game_over = check_game_over(game_field)
        if is_game_over:
            break

    print("Гру завершено.")


main()
