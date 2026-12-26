import src.config as config
import src.utils as utils


def change_game_field(field_list: list = None, number: int = 1) -> list:
    """Оновлює одну вільну клітинку ігрового поля на символ гравця та повертає поле.

    Якщо список field_list пустий, то видає повідомлення "Список порожній".
    Після чого запитує координати клітинки (рядок і стовпець у межах `1..3`) через
    `get_interval_number`. Якщо обрана клітинка вже містить символи гравців, то
    виводить відповідне повідомлення та просить обрати іншу. Якщо номер гравця
    (`1` або `2`), ставить `"X"` (для гравця `1`) або `"0"` (для гравця `2`),
    виводить оновлений список у консоль і повертає його.

    Args:
        field_list (list, optional): Двовимірний список або послідовність рядків
            ігрового поля (очікується розмір щонайменше 3x3). Якщо передано
            `None`, За замовчуванням `None`.
        number (int, optional): номер гравця. Якщо номер не дорівнює 1 або 2, то
            виводиться повідомлення про неправильний номер.

    Returns:
        list: Оновлений список рядків `game_field` після запису одного ходу.

    Side Effects
        * Виводить `"Це поле вже використано"` через `print`, якщо клітинка
          зайнята символом `PLAYER1_SYMBOL` або `PLAYER2_SYMBOL`.
        * Виводить оновлений список `field_list` через `show_game_field(field_list)`.
        * Змінює вкладений список-рядок на місці
        (`field_list[ind_row][ind_col] = PLAYER1_SYMBOL або PLAYER2_SYMBOL`).
    """
    empty_list = []
    if field_list is None:
        print("Список порожній")
        return empty_list

    if number not in (1, 2):
        print("неправильний номер гравця")
        return empty_list

    while True:
        ind_row = (
            utils.get_interval_number(
                "Введіть номер строки (1-3): ", 1, config.SIZE_ROW
            )
            - 1
        )
        ind_col = (
            utils.get_interval_number(
                "Введіть номер колонки (1-3): ", 1, config.SIZE_COL
            )
            - 1
        )
        field_symbol = field_list[ind_row][ind_col]
        if (
            field_symbol == config.PLAYER1_SYMBOL
            or field_symbol == config.PLAYER2_SYMBOL
        ):
            print("Це поле вже використано")
            continue

        if number == 1:
            field_list[ind_row][ind_col] = config.PLAYER1_SYMBOL
        else:
            field_list[ind_row][ind_col] = config.PLAYER2_SYMBOL

        # utils.show_game_field(field_list)
        return field_list


def check_winner(
    field_list: list = None,
) -> bool:
    """Перевіряє, чи є переможець на ігровому полі, виводить результат
    і повертає `bool`.

    Перевіряє наявність однакового символу перемоги
    (`"X"` — гравець `1`, `"0"` — гравець `2`) у:
    1. кожному рядку довжини `size_col`;
    2. кожній колонці висоти `size_row`;
    3. головній діагоналі (з верхнього лівого кута);
    4. побічній діагоналі (з нижнього лівого кута).
    При виявленні заповненої лінії виводить повідомлення у консоль та одразу
    повертає `True`. Якщо переможця не знайдено, повертає `False`.

    Args:
        field_list (list, optional): Двовимірний список або послідовність рядків
            ігрового поля. За замовчуванням `None`.

    Returns:
        bool: `True`, якщо знайдено повний виграшний рядок, колонку або
            діагональ із символів `"X"` чи `"0"`; інакше `False`.

    Side Effects:
        * Виводить у стандартний вивід (`print`) інформацію про заповнену
          лінію та переможця (`1` для `"X"`, `2` для `"0"`), якщо умову
          перемоги виконано.
    """

    if field_list is None:
        print("Список порожній")
        return False

    # Перевірка рядків на переможця
    for i in range(config.SIZE_ROW):
        symbol = field_list[i][0]
        if symbol == config.PLAYER1_SYMBOL or symbol == config.PLAYER2_SYMBOL:
            is_check_row = True
            for j in range(1, config.SIZE_COL):
                if not field_list[i][j] == symbol:
                    is_check_row = False
                    break

            if is_check_row:
                if symbol == config.PLAYER1_SYMBOL:
                    winner = 1
                else:
                    winner = 2

                print(f"Заповнений рядок {i + 1}. Переміг гравець {winner}")
                return True

    # Перевірка стовпчиків на переможця
    for j in range(config.SIZE_COL):
        symbol = field_list[0][j]
        if symbol == config.PLAYER1_SYMBOL or symbol == config.PLAYER2_SYMBOL:
            is_check_col = True

            for i in range(1, config.SIZE_ROW):
                if not field_list[i][j] == symbol:
                    is_check_col = False
                    break

            if is_check_col:
                if symbol == config.PLAYER1_SYMBOL:
                    winner = 1
                else:
                    winner = 2

                print(f"Заповнена колонка {j + 1}. Переміг гравець {winner}")
                return True

    # Перевірка діагоналі 1 на переможця
    symbol = field_list[0][0]
    if symbol == config.PLAYER1_SYMBOL or symbol == config.PLAYER2_SYMBOL:
        is_check_diag = True
        for i in range(config.SIZE_ROW):
            if not field_list[i][i] == symbol:
                is_check_diag = False
                break

        if is_check_diag:
            if symbol == config.PLAYER1_SYMBOL:
                winner = 1
            else:
                winner = 2

            print(f"Заповнена діагональ 1. Переміг гравець {winner}")
            return True

    # Перевірка діагоналі 2 на переможця
    symbol = field_list[config.SIZE_ROW - 1][0]
    if symbol == config.PLAYER1_SYMBOL or symbol == config.PLAYER2_SYMBOL:
        is_check_diag = True

        for i in range(config.SIZE_ROW):
            if not field_list[config.SIZE_ROW - 1 - i][i] == symbol:
                is_check_diag = False
                break

        if is_check_diag:
            if symbol == config.PLAYER1_SYMBOL:
                winner = 1
            else:
                winner = 2

            print(f"Заповнена діагональ 2. Переміг гравець {winner}")
            return True

    return False


def check_game_over(field_list: list = None) -> bool:
    """Перевіряє, чи заповнені всі клітинки ігрового поля символами `"X"` або `"0"`.

    Починає підрахунок вільних клітинок із `SIZE_ROW * SIZE_COL` і зменшує
    лічильник на `1` за кожну клітинку , яка містить `"X"` або `"0"`.
    Якщо вільних місць не залишилося (`count_symbol == 0`), виводить
    повідомлення та повертає `True`; інакше повертає `False`.

    Args:
        field_list (list, optional): Двовимірний список або послідовність рядків
            ігрового поля. За замовчуванням `None`.

    Returns:
        bool: `True`, якщо всі `size_row * size_col` клітинок містять `"X"`
            або `"0"` (вільних місць немає); `False`, якщо хоча б одна клітинка
            не містить ці символи.

    Side Effects:
        * Виводить `"Вільних місць немає.", якщо `count_symbol == 0`.
    """
    if field_list is None:
        print("Список порожній")
        return False

    count_symbol = config.SIZE_ROW * config.SIZE_COL
    for i in range(config.SIZE_ROW):
        for j in range(config.SIZE_COL):
            if (
                field_list[i][j] == config.PLAYER1_SYMBOL
                or field_list[i][j] == config.PLAYER2_SYMBOL
            ):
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

    Side Effects:
        * Зчитує дані користувача та виводить проміжні стани й повідомлення
          у консоль через викликані допоміжні функції.
        * Виводить `"Гру завершено."` після завершення ігрового циклу.
    """
    game_field = utils.create_game_field()
    utils.show_game_field(game_field)
    number_player = 0
    while True:
        print(f"Хід гравця {number_player + 1}")
        game_field = change_game_field(game_field, number_player + 1)
        utils.show_game_field(game_field)

        is_winner = check_winner(game_field)
        if is_winner:
            break

        is_game_over = check_game_over(game_field)
        if is_game_over:
            break

        number_player = (number_player + 1) % 2

    print("Гру завершено.")


main()
