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
# for color in colors:
#     if color == "blue":
#         colors.remove("blue")
# print(colors)
#
# colors.sort()
# print(colors)
#
# for index in range(len(colors)):
#     print(f"{index + 1}. {colors[index]}")

# Завдання 2
text = input("Введіть слова через пробіл: ")
list = text.split(" ")
print(list)
for i in range(len(list)):
    list[i] = "**" + list[i] + "**"
print(list)
new_text = ", ".join(list)
print(new_text)
