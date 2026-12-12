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
def remove_item(prev_list, item):
    while item in prev_list:
        prev_list.remove(item)
    return


numbers = [1, 2, 3, 4, 5]
remove_item(numbers, 5)
print(numbers)

# Завдання 4


def show_options():
    print("Варіанти дій")
    print("1. Показати плейлист")
    print("2. Додати пісню (в кінець списку)")
    print("3. Видалити пісню за назвою")
    print("4. Знайти пісню за частиною назви")
    print("5. Перемішати плейлист")
    print("6. Вихід")


def show_list(items, heading):
    if not items:
        print("Список порожній")
        return
    for item in items:
        print(" " + str(item))


def show_playlist(playlist):
    if not playlist:
        print("Плейлист порожній")
        return
    show_list(playlist, "Ваш плейлист")


def get_song():
    song_name = input("Введіть назву пісні: ")
    song_name = song_name.strip()
    song_name = song_name.lower()
    return song_name


def add_song(playlist, song):
    if not song:
        print("Назва не може бути порожньою")
    elif song in playlist:
        print(f'Пісня "{song}" є в плейлисті')
    else:
        playlist.append(song)
        print(f'Пісня "{song}" додано')


def remove_song(playlist, song):
    if song in playlist:
        playlist.remove(song)
        print(f'Пісня під назвою "{song}" видалено')
    else:
        print(f'Пісня під назвою "{song}" немає в плейлисті')


def find_song(playlist, part):
    found_song = [song for song in playlist if part in song]
    if found_song:
        show_list(found_song, f'Знайдені пісні за запитом "{part}"')
    else:
        print(f'Пісні, що за запитом "{part}", не знайдено.')


def shuffle_playlist(playlist):
    random.shuffle(playlist)
    print("Плейлист перемішено")


playlist = []
while True:
    show_options()
    action = int(input("Виберіть один з варіантів: "))
    if action < 1 or action > 6:
        print("Неправильна дія")
        continue

    if action == 6:
        print("Завершення покупок")
        break

    if action == 1:
        show_playlist(playlist)
    elif action == 2:
        add_song(playlist, get_song())
    elif action == 4:
        find_song(playlist, get_song())
    elif action == 5:
        shuffle_playlist(playlist)
    elif action == 3:
        remove_song(playlist, get_song())
