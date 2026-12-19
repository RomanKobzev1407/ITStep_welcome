def create_game_field(hint_text: str) -> list:
    """Запитує та валідує таємне слово для гри, повертаючи його у вигляді
    списку великих літер.

    Функція працює в нескінченному циклі, доки користувач не введе рядок,
    що складається виключно з літер (`str.isalpha()`). Пробіли, цифри,
    розділові знаки та порожні рядки відхиляються з виведенням повідомлення
    в консоль.

    Args:
        hint_text: Текст підказки або запиту, який передається у функцію
            `input()` під час очікування введення від користувача.

    Returns:
        list: Список окремих символів таємного слова, приведених до верхнього
            регістру (наприклад, `['С', 'Л', 'О', 'В', 'О']`).

    Side Effects:
        - Зчитує дані зі стандартного вводу (`stdin`) через `input()`.
        - Виводить повідомлення про помилку валідації у стандартний вивід
          (`stdout`), якщо введення не містить лише літер.

    Note:
        Оскільки використовується `str.isalpha()`, в Unicode слова з діакритичними
        знаками або кирилицею вважаються валідними, але пробіли чи дефіси
        (наприклад, складені слова) викличуть повторний запит.

    Example:
        >>> # Припустимо, користувач ввів "кіт"
        >>> field = create_game_field("Введіть таємне слово: ")
        >>> print(field)
        ['К', 'І', 'Т']
    """
    while True:
        secret_word = input(hint_text)
        if not secret_word.isalpha():
            print("Слово повинно містити тільки літери")
            continue

        upper_secret_word = secret_word.upper()
        upper_secret_word_list = list(upper_secret_word)
        return upper_secret_word_list


def show_hidden_game_field(hidden_list: list = None) -> str:
    """Об'єднує елементи списку в рядок, виводить стан прихованого слова
    та повертає його.

    Функція копіює елементи з переданого списку `hidden_list` (якщо він не `None`),
    склеює їх у суцільний рядок, друкує повідомлення в консоль із поточним
    відображенням слова та повертає сформований рядок.

    Args:
        hidden_list: Список символів або фрагментів поточного стану слова
            (наприклад, `['К', '*', 'Т']` або `['_', '_', '_']`). За
            замовчуванням `None`, що відповідає порожньому рядку.

    Returns:
        str: Рядок, отриманий об'єднанням елементів `hidden_list` без роздільників
            (або порожній рядок `""`, якщо `hidden_list` дорівнює `None` чи порожній).

    Side Effects:
        - Виводить у стандартний вивід (`stdout`) рядок формату
          `"Скрите слово <hidden_word>"`.

    Note:
        Значення за замовчуванням у сигнатурі `hidden_list: list = None` безпечне
        щодо мутацій, оскільки всередині створюється новий список `hidden_word_list`.
        Якщо елементи `hidden_list` не є рядками (`str`), `"".join()`
        викличе `TypeError`.

    Example:
        >>> word = show_hidden_game_field(["К", "*", "Т"])
        Скрите слово К*Т
        >>> print(word)
        К*Т
        >>> show_hidden_game_field()
        Скрите слово
        ''
    """
    hidden_word_list = []
    if hidden_list is not None:
        for item in hidden_list:
            hidden_word_list.append(item)

    hidden_word = "".join(hidden_word_list)
    print(f"Скрите слово {hidden_word}")
    return hidden_word


def change_letter_list(hint_text: str, letter_list: list = None) -> list:
    """Запитує нову літеру, перевіряє її коректність і повертає оновлений список літер.

    Функція копіює елементи переданого списку `letter_list` (якщо він не `None`),
    а потім у циклі очікує введення від користувача. Якщо введене значення не є
    літерою (`str.isalpha()`) або вже присутнє в списку (після приведення до
    верхнього регістру), виводить відповідне повідомлення та повторює запит.
    Першу коректну нову літеру додає до копії списку й повертає її.

    Args:
        hint_text: Текст підказки або запиту, який передається у функцію
            `input()` під час очікування введення від користувача.
        letter_list: Список уже обраних літер (наприклад, `['А', 'О']`). За
            замовчуванням `None`, що означає порожній початковий список.

    Returns:
        list: Новий список літер у верхньому регістрі, що містить попередні
            елементи з `letter_list` та одну нову валідну літеру.

    Side Effects:
        - Зчитує дані зі стандартного вводу (`stdin`) через `input()`.
        - Виводить у стандартний вивід (`stdout`) повідомлення про невалідне
          введення (`"Це не літера"`), повторний вибір (`"Ця літера вже обиралася"`)
          та оновлений список (`"Список літер [...]" `).

    Note:
        Вихідний список `letter_list` не змінюється на місці (створюється нова
        копія `user_list`). Перевірка `letter.isalpha()` поверне `True` і для
        рядків із кількох літер (наприклад, `"аб"`), а порівняння на дублікати
        відбувається вже після `letter.upper()`.

    Example:
        >>> # Припустимо, користувач спочатку ввів "1", потім "а", потім "К"
        >>> updated = change_letter_list("Введіть літеру: ", ["А"])
        Це не літера
        Ця літера вже обиралася
        Список літер ['А', 'К']
        >>> print(updated)
        ['А', 'К']
    """
    user_list = []
    if letter_list is not None:
        for item in letter_list:
            user_list.append(item)

    while True:
        letter = input(hint_text)
        if not letter.isalpha():
            print("Це не літера")
            continue

        upper_letter = letter.upper()
        if upper_letter in user_list:
            print("Ця літера вже обиралася")
            continue
        user_list.append(upper_letter)
        print(f"Список літер {user_list}")
        return user_list


def create_hidden_game_field(
    secret_list: list = None, letter_list: list = None
) -> list:
    """Формує маску прихованого слова з відкритими вгаданими літерами.

    Функція копіює передані списки `secret_list` та `letter_list` (якщо вони не
    `None`), створює початковий список із символів `'_'` довжиною `len(secret_list)`
    і замінює позиції `'_'` на відповідні літери з `letter_list`, якщо вони
    збігаються з символами таємного слова.

    Args:
        secret_list: Список символів таємного слова (наприклад,
            `['К', 'І', 'Т']`). За замовчуванням `None`.
        letter_list: Список вгаданих або спробованих користувачем літер
            (наприклад, `['К', 'А', 'Т']`). За замовчуванням `None`.

    Returns:
        list: Новий список символів довжиною `len(secret_list)`, де
            невідкриті літери позначено як `'_'`, а збіги з `letter_list` —
            відповідними символами слова.

    Raises:
        TypeError: Якщо `secret_list` дорівнює `None` (оскільки в циклі
            використовується `len(secret_list)` без перевірки на `None`).

    Note:
        Хоча функція копіює `secret_list` і `letter_list` у `word_list` та
        `user_list`, подальші звернення до `len(secret_list)` та індексація
        `secret_list[i]` працюють безпосередньо з вихідним параметром
        `secret_list`.

    Example:
        >>> create_hidden_game_field(['К', 'І', 'Т'], ['К', 'Т'])
        ['К', '_', 'Т']
        >>> create_hidden_game_field(['К', 'І', 'Т'], [])
        ['_', '_', '_']
    """
    word_list = []
    if secret_list is not None:
        for item in secret_list:
            word_list.append(item)
    user_list = []
    if letter_list is not None:
        for item in letter_list:
            user_list.append(item)

    hidden_word_list = []
    for _i in range(len(secret_list)):
        hidden_word_list.append("_")

    for i in range(len(secret_list)):
        if len(user_list) > 0:
            for j in range(len(user_list)):
                if secret_list[i] == user_list[j]:
                    hidden_word_list[i] = user_list[j]

    return hidden_word_list


def check_winner(secret_list: list = None, hidden_list: list = None) -> bool:
    """Перевіряє, чи повністю відкрито таємне слово в поточному стані гри.

    Функція копіює списки `secret_list` та `hidden_list` (якщо вони не `None`),
    поелементно порівнює їх і повертає `True`, якщо всі символи збігаються.
    У разі повного збігу виводить повідомлення `"Успішне заповнення! "` у консоль.

    Args:
        secret_list: Список символів таємного слова (наприклад,
            `['К', 'І', 'Т']`). За замовчуванням `None`.
        hidden_list: Список поточних символів прихованого слова (наприклад,
            `['К', 'І', 'Т']` або `['К', '_', 'Т']`). За замовчуванням `None`.

    Returns:
        bool: `True`, якщо кожен символ `word_list[i]` дорівнює відповідному
            символу `hidden_word_list[i]`, інакше `False`.

    Raises:
        TypeError: Якщо `secret_list` дорівнює `None` (оскільки використовується
            `len(secret_list)` без перевірки на `None`).
        IndexError: Якщо `hidden_list` коротший за `secret_list` (при зверненні
            до `hidden_word_list[i]`).

    Side Effects:
        - Виводить у стандартний вивід (`stdout`) рядок `"Успішне заповнення! "`,
          якщо перевірка завершилася успішно (`is_check_correct` дорівнює `True`).

    Note:
        Для перевірки використовується `len(secret_list)` і `range(len(secret_list))`,
        а не довжина скопійованих списків `word_list` чи `hidden_word_list`.
        Якщо передати обидва списки порожніми (`[]` і `[]`), цикл не виконається
        і функція поверне `True`.

    Example:
        >>> check_winner(['К', 'І', 'Т'], ['К', 'І', 'Т'])
        Успішне заповнення!
        True
        >>> check_winner(['К', 'І', 'Т'], ['К', '_', 'Т'])
        False
    """
    word_list = []
    if secret_list is not None:
        for item in secret_list:
            word_list.append(item)
    hidden_word_list = []
    if hidden_list is not None:
        for item in hidden_list:
            hidden_word_list.append(item)

    is_check_correct = True
    for i in range(len(secret_list)):
        if not word_list[i] == hidden_word_list[i]:
            is_check_correct = False
            break
    if is_check_correct:
        print("Успішне заповнення! ")
    return is_check_correct


def check_game_over(attempts_number: int, max_attempts_number: int = 10) -> bool:
    """Перевіряє, чи досягнуто або перевищено ліміт спроб у грі.

    Порівнює поточну кількість спроб `attempts_number` із максимально дозволеною
    кількістю спроб `max_attempts_number`. Якщо умова
    `attempts_number >= max_attempts_number`
    виконується, виводить повідомлення в консоль і повертає `True`; інакше
    повертає `False`.

    Args:
        attempts_number: Поточна кількість зроблених або невдалих спроб (має
            бути невід'ємним цілим числом).
        max_attempts_number: Максимально допустима кількість спроб до
            завершення гри. За замовчуванням `10`.

    Returns:
        bool: `True`, якщо `attempts_number >= max_attempts_number` (гру
            завершено через вичерпання ліміту), інакше `False`.

    Side Effects:
        - Виводить у стандартний вивід (`stdout`) рядок
          `"Кількість невдалих спроб перевищила лімит."`, коли
          `attempts_number >= max_attempts_number`.

    Note:
        Оператор `>=` означає, що ліміт вважається вичерпаним уже на
        `10`-й спробі (за значенням за замовчуванням), а не лише при
        перевищенні `10`.

    Example:
        >>> check_game_over(3, max_attempts_number=10)
        False
        >>> check_game_over(10)
        Кількість невдалих спроб перевищила лімит.
        True
    """
    if attempts_number >= max_attempts_number:
        print("Кількість невдалих спроб перевищила лімит.")
        return True
    else:
        return False


def main():
    """Запускає головний ігровий цикл консольної гри у вгадування слова.

    Функція ініціалізує початковий стан гри: запитує таємне слово через
    `create_game_field`, формує початкову маску з `'_'`, відображає її через
    `show_hidden_game_field` і встановлює лічильник невдалих спроб у `0`.
    Далі в циклі `while True` запитує нову літеру (`change_letter_list`),
    оновлює приховане слово (`create_hidden_game_field`), перевіряє, чи
    відкрилася хоча б одна нова літера (інакше збільшує `negative_attempts_number`),
    і перевіряє умови завершення гри через `check_winner` та `check_game_over`.

    Args:
        None

    Returns:
        None

    Side Effects:
        - Зчитує дані зі стандартного вводу (`stdin`) через виклики
          `create_game_field` та `change_letter_list`.
        - Виводить у стандартний вивід (`stdout`) поточний стан прихованого слова,
          кількість невдалих спроб, повідомлення про перемогу або вичерпання
          спроб (через допоміжні функції) та фінальний рядок `"Гру завершено."`.

    Note:
        Лічильник `negative_attempts_number` збільшується лише тоді, коли
        поточний хід не змінив жодного символу в масці прихованого слова.
        Умова програшу перевіряється з параметрами за замовчуванням у
        `check_game_over(negative_attempts_number)` (ліміт за замовчуванням — `10`).
        У коді є незначна одруківка в назві змінної `lenght` (замість `length`).

    Example:
        >>> main()  # Запускає інтерактивну гру в консолі до перемоги або програшу
    """
    letter_list = []
    game_field = create_game_field("Загадайте слово: ")
    lenght = len(game_field)
    hidden_word_list = []
    for _i in range(lenght):
        hidden_word_list.append("_")
    show_hidden_game_field(hidden_word_list)
    negative_attempts_number = 0

    while True:
        letter_list = change_letter_list("Оберіть одну літеру :", letter_list)
        new_hidden_word_list = create_hidden_game_field(game_field, letter_list)
        show_hidden_game_field(new_hidden_word_list)
        is_change = False
        for i in range(lenght):
            if not new_hidden_word_list[i] == hidden_word_list[i]:
                is_change = True
                break

        if not is_change:
            negative_attempts_number += 1

        hidden_word_list = new_hidden_word_list
        print(f"Кількість невдалих спроб {negative_attempts_number}.")

        is_winner = check_winner(game_field, hidden_word_list)
        if is_winner:
            break

        is_game_over = check_game_over(negative_attempts_number)
        if is_game_over:
            break

    print("Гру завершено.")


main()
