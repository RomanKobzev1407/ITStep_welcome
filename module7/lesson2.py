import random

# Завдання 1
# def show_list(items, heading):
#     if not items:
#         print("Список порожній")
#         return
#     print(heading)
#     for item in items:
#         print("  " + str(item))
#
#
# # приклад використання
# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика")
#
# show_list([], "Bміст кошика")


# Завдання 2
# def find_names(names, letter):
#     correct_names = []
#
#     for name in names:
#         if name.lower().startswith(letter.lower()):
#             correct_names.append(name)
#
#     return correct_names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names, "а")
#
# print(filtered_names)


# Завдання 3
# def remove_item(prev_list, item):
#     while item in prev_list:
#         prev_list.remove(item)
#     return
#
#
# numbers = [1, 2, 3, 4, 5]
# remove_item(numbers, 5)
# print(numbers)


# Завдання 4 та 5
def get_interval_number(hint_text, min_value, max_value):
    while True:
        number = int(input(hint_text))
        if number >= min_value and number <= max_value:
            break
        else:
            print("Некоректна величина")
    return number


def show_actions():
    print("Варіанти дій")
    print("1. Показати плейлист")
    print("2. Додати пісню (в кінець списку)")
    print("3. Видалити пісню за назвою")
    print("4. Знайти пісню за частиною назви")
    print("5. Перемішати плейлист")
    print("6. Показати плейлист в алфавітному порядку")
    print("7. Вихід")


def show_playlist(playlist):
    if not playlist:
        print("Плейлист порожній")
        return
    for i in range(len(playlist)):
        print(str(i + 1) + ". " + playlist[i])


def get_song():
    song_name = input("Введіть назву пісні: ")
    song_name = song_name.strip()
    song_name = song_name.lower()
    return song_name


def get_part_song():
    song_name = input("Введіть назву або частину назви: ")
    song_name = song_name.strip()
    song_name = song_name.lower()
    return song_name


def add_song(playlist, song_name):
    if not song_name:
        print("Назва не може бути порожньою")
    elif song_name in playlist:
        print(f'Пісня "{song_name}" вже є в плейлисті')
    else:
        playlist.append(song_name)
        print(f'Пісню "{song_name}" додано')


def remove_song(playlist, song_name):
    if song_name in playlist:
        playlist.remove(song_name)
        print(f'Пісню під назвою "{song_name}" видалено')
    else:
        print(f'Пісню під назвою "{song_name}" немає в плейлисті')


def find_song(playlist, part):
    result_list = []
    count_song = 0
    for item in playlist:
        if part in item:
            result_list.append(item)
            count_song += 1
    if count_song > 0:
        print(f"В плейлисті знайдено {count_song} пісень за запитом")
        print(result_list)
    else:
        print("Пісень за запитом не знайдено")


def shuffle_playlist(playlist):
    random.shuffle(playlist)
    print("Плейлист перемішано")


def sort_playlist(playlist):
    sorted_playlist = sorted(playlist)
    show_playlist(sorted_playlist)


playlist = []
while True:
    show_actions()
    action = get_interval_number("Оберіть свій варіант ", 1, 7)

    if action == 7:
        print("Завершення роботи")
        break

    if action == 1:
        show_playlist(playlist)
    elif action == 2:
        song_name = get_song()
        add_song(playlist, song_name)
    elif action == 3:
        song_name = get_song()
        remove_song(playlist, song_name)
    elif action == 4:
        song_name = get_part_song()
        find_song(playlist, song_name)
    elif action == 5:
        shuffle_playlist(playlist)
    elif action == 6:
        sort_playlist(playlist)
