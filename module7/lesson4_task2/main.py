import random


def create_game_field(
    size_row: int = 4,
    size_col: int = 4,
) -> list:
    """Генерує випадково заповнене двовимірне ігрове поле для гри «П'ятнашки».

    Формує матрицю розміром `size_row` × `size_col`, випадково розподіляючи
    рядкові значення від `"1"` до `"15"` та порожню клітинку `"."` шляхом
    випадкового вибору й видалення елементів зі списку.

    Args:
        size_row (int, optional): Кількість рядків ігрового поля.
            За замовчуванням `4`.
        size_col (int, optional): Кількість стовпців ігрового поля.
            За замовчуванням `4`.

    Returns:
        list[list[str]]: Двовимірний список (матриця рядків) розміром
            `size_row` × `size_col` із випадково розміщеними елементами.

    Raises:
        ValueError: Якщо `size_row * size_col` перевищує початкову довжину
            списку з 16 елементів (виникає помилка `random.randint(a, b)`
            при `a > b`).
        IndexError: Якщо `size_row * size_col` менше 16 і поле не вміщує
            всі елементи — частина елементів залишиться невикористаною.

    Note:
        - Для роботи функції потрібен імпортований модуль `random`.
        - Під час виконання функція виводить у консоль кожен згенерований
          випадковий індекс, а наприкінці — усе сформоване поле.
        - Випадкова розстановка не гарантує, що початкова конфігурація
          поля «П'ятнашок» є розв'язною.
    """

    number_list = [
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10",
        "11",
        "12",
        "13",
        "14",
        "15",
        ".",
    ]
    game_field = []
    for _i in range(size_row):
        row = []
        for _j in range(size_col):
            max_ind = len(number_list)
            ind = random.randint(0, max_ind - 1)
            print(ind)
            row.append(number_list[ind])
            number_list.pop(ind)
        game_field.append(row)
    print(game_field)
    return game_field


def show_game_field(
    field_list: list = None, size_row: int = 4, size_col: int = 4
) -> list:
    """Копіює передане ігрове поле та виводить його рядки в консоль.

    Створює новий список із верхньорівневих елементів `field_list` (якщо він
    переданий), послідовно друкує перші `size_row` елементів у консоль та
    повертає сформований список.

    Args:
        field_list (list, optional): Двовимірний список (або інша послідовність
            рядків), що представляє ігрове поле. За замовчуванням `None`.
        size_row (int, optional): Кількість рядків, які потрібно вивести
            в консоль. За замовчуванням `4`.
        size_col (int, optional): Кількість стовпців ігрового поля
            (у поточній реалізації безпосередньо не використовується).
            За замовчуванням `4`.

    Returns:
        list: Новий список, що містить елементи `field_list` у вихідному
            порядку, або порожній список `[]`, якщо `field_list` дорівнює `None`.

    Raises:
        IndexError: Якщо `game_field` порожній або містить менше елементів,
            ніж `size_row` (наприклад, коли `field_list=None` або
            `len(game_field) < size_row`).
        TypeError: Якщо `size_row` не є цілим числом (`int`).
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)

    for i in range(size_row):
        print(game_field[i])
    return game_field


def search_element(
    field_list: list = None, element: str = ".", size_row: int = 4, size_col: int = 4
) -> list:
    """Знаходить координати першого входження заданого елемента на ігровому полі.

    Копіює верхньорівневі елементи `field_list` (якщо він переданий),
    порядково перебирає клітинки в межах `size_row` × `size_col` та повертає
    індекси `[рядок, стовпець]` першого знайденого збігу з `element`.

    Args:
        field_list (list, optional): Двовимірний список (або інша послідовність
            рядків), що представляє ігрове поле. За замовчуванням `None`.
        element (str, optional): Шукане значення елемента (за замовчуванням
            порожня клітинка `"."`).
        size_row (int, optional): Кількість рядків для пошуку.
            За замовчуванням `4`.
        size_col (int, optional): Кількість стовпців для пошуку.
            За замовчуванням `4`.

    Returns:
        list: Список із двох цілих чисел `[i, j]`, де `i` — індекс рядка,
            а `j` — індекс стовпця першого знайденого елемента. Повертає
            `None`, якщо елемент не знайдено або цикл завершився без збігу.

    Raises:
        IndexError: Якщо `field_list` має менше рядків, ніж `size_row`,
            окремий рядок має менше елементів, ніж `size_col`, або
            `field_list=None` (оскільки `game_field` залишається порожнім).
        TypeError: Якщо `game_field[i]` не підтримує індексування за `j` або
            `size_row` / `size_col` не є цілими числами (`int`).
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)

    coord_empty = []
    for i in range(size_row):
        for j in range(size_col):
            if game_field[i][j] == element:
                coord_empty.append(i)
                coord_empty.append(j)
                return coord_empty


def change_game_field(field_list: list = None) -> list:
    """Виконує один хід гравця у грі «П'ятнашки», обмінюючи місцями обраний елемент
     і порожню клітинку.

    Копіює верхньорівневі елементи `field_list` (якщо він переданий), знаходить
    координати порожньої клітинки `"."` через `search_element`, у циклі
    запитує в користувача значення елемента для переміщення та перевіряє, чи
    він допустимий і розташований сусідньо по горизонталі або вертикалі
    (`|Δrow| + |Δcol| == 1`). Після коректного ходу змінює елементи місцями на
    полі та повертає оновлений список.

    Args:
        field_list (list, optional): Двовимірний список (або інша послідовність
            рядків), що представляє поточне ігрове поле. За замовчуванням `None`.

    Returns:
        list: Оновлений двовимірний список із виконаним переміщенням вибраного
            елемента на місце порожньої клітинки `"."`.

    Raises:
        NameError: Якщо функція `search_element` не визначена або не імпортована
            в поточній області видимості.
        TypeError: Якщо `search_element(game_field)` повертає `None` (порожню
            клітинку не знайдено), або якщо `search_element(game_field, element)`
            повертає `None` (елемент є в `number_list`, але відсутній на полі).
        IndexError: Якщо `field_list` порожній або має менше рядків/стовпців,
            ніж очікує `search_element` (`4 × 4` за замовчуванням).
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)
    number_list = [
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10",
        "11",
        "12",
        "13",
        "14",
        "15",
        ".",
    ]
    while True:
        coord_empty = search_element(game_field)
        empty_row = coord_empty[0]
        empty_col = coord_empty[1]
        # print(coord_empty)
        element = input(
            "Введіть елемент, який має помінятися позицією з пустим полем : "
        )
        if element not in number_list:
            print("Такого елементу немає")
            continue
        coord_element = search_element(game_field, element)
        element_row = coord_element[0]
        element_col = coord_element[1]
        # print(coord_element)
        horizontal_offset = element_row - empty_row
        vertical_offset = element_col - empty_col
        # print(horizontal_offset)
        # print(vertical_offset)
        offset_module = abs(horizontal_offset) + abs(vertical_offset)
        if not offset_module == 1:
            print("Переміщення неможливе ")
            continue

        game_field[empty_row][empty_col] = element
        game_field[element_row][element_col] = "."

        return game_field


def check_winner(
    field_list: list = None,
    size_row: int = 4,
    size_col: int = 4,
) -> bool:
    """Перевіряє, чи зібрано переможну конфігурацію поля у грі «П'ятнашки».

    Копіює верхньорівневі елементи `field_list` (якщо він переданий), порядково
    зіставляє елементи поля в межах `size_row` × `size_col` з еталонним
    списком `["1", ..., "15", "."]`. Якщо всі перевірені клітинки збігаються,
    виводить повідомлення в консоль і повертає `True`; в іншому випадку
    неявно повертає `None`.

    Args:
        field_list (list, optional): Двовимірний список (або інша послідовність
            рядків), що представляє поточне ігрове поле. За замовчуванням `None`.
        size_row (int, optional): Кількість рядків для перевірки.
            За замовчуванням `4`.
        size_col (int, optional): Кількість стовпців для перевірки.
            За замовчуванням `4`.

    Returns:
        bool: Повертає `True`, якщо всі елементи в межах `size_row` × `size_col`
            відповідають цільовому порядку `number_list`. Якщо знайдено
            невідповідність (або цикл завершився), функція завершується без
            `return` і повертає `None`.

    Raises:
        IndexError: Якщо `field_list` порожній, містить менше рядків ніж
            `size_row`, рядок коротший за `size_col`, або `size_row * size_col`
            перевищує довжину `number_list` (16 елементів).
        TypeError: Якщо `game_field[i]` не підтримує індексування за `j` або
            `size_row` / `size_col` не є цілими числами (`int`).
    """
    game_field = []
    if field_list is not None:
        for item in field_list:
            game_field.append(item)

    number_list = [
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7",
        "8",
        "9",
        "10",
        "11",
        "12",
        "13",
        "14",
        "15",
        ".",
    ]
    is_check_correct = True
    for i in range(size_row):
        for j in range(size_col):
            ind = i * size_col + j
            if not game_field[i][j] == number_list[ind]:
                is_check_correct = False
                break
    if is_check_correct:
        print("Успішне заповнення! ")
        return True


def check_game_over(attempts_number: int, max_attempts_number: int = 100) -> bool:
    """Перевіряє, чи вичерпано ліміт спроб переміщення у грі.

    Порівнює поточну кількість виконаних спроб `attempts_number` із максимально
    допустимою кількістю `max_attempts_number`. Якщо ліміт досягнуто або
    перевищено, виводить повідомлення в консоль і повертає `True`; інакше
    повертає `False`.

    Args:
        attempts_number (int): Поточна кількість використаних спроб переміщення.
        max_attempts_number (int, optional): Максимально допустима кількість
            спроб до завершення гри. За замовчуванням `100`.

    Returns:
        bool: `True`, якщо `attempts_number >= max_attempts_number` (ліміт
            спроб вичерпано), або `False`, якщо спроби ще залишилися.

    Raises:
        TypeError: Якщо `attempts_number` або `max_attempts_number` не є
            об'єктами типу, що підтримує порівняння `>=` з `int` (наприклад,
            має значення `None`).
    """
    if attempts_number >= max_attempts_number:
        print("Кількість спроб переміщення перевищено.")
        return True
    else:
        return False


def main():
    """Запускає головний ігровий цикл консольної гри «П'ятнашки».

    Ініціалізує нове ігрове поле через `create_game_field`, виводить його
    початковий стан за допомогою `show_game_field` та встановлює лічильник
    спроб `attempts_number = 0`. У циклі виконує хід гравця (`change_game_field`),
    збільшує лічильник спроб, оновлює вивід поля й лічильника в консолі та
    перевіряє умови завершення гри — перемогу (`check_winner`) або вичерпання
    ліміту спроб (`check_game_over`). Після виходу з циклу виводить фінальне
    повідомлення `"Гру завершено."`.

    Returns:
        None: Функція не повертає значення.

    Raises:
        NameError: Якщо одна з допоміжних функцій (`create_game_field`,
            `show_game_field`, `change_game_field`, `check_winner`,
            `check_game_over`) не визначена або не імпортована в поточній
            області видимості.
        IndexError, TypeError, ValueError: Можуть виникнути всередині
            викликаних допоміжних функцій за некоректного стану поля або
            вхідних даних (наприклад, при пошкодженому полі чи помилках
            індексування).
    """
    game_field = create_game_field()
    show_game_field(game_field)
    attempts_number = 0

    while True:
        game_field = change_game_field(game_field)
        attempts_number += 1
        show_game_field(game_field)
        print(f"Кількість спроб переміщення {attempts_number}.")

        is_winner = check_winner(game_field)
        if is_winner:
            break

        is_game_over = check_game_over(attempts_number)
        if is_game_over:
            break

    print("Гру завершено.")


main()
