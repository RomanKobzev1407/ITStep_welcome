my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

summary_list = []
summary_list = my_list + friend_list
print(f"Список товарыв в обох списках: {summary_list}")

length_list = len(summary_list)
print(length_list)
unique_list = []
duplicated_list = []
for i in range(length_list):
    if summary_list[i] in summary_list[i + 1 :]:
        duplicated_list.append(summary_list[i])
    else:
        unique_list.append(summary_list[i])
print(f"Список товарів (без повторень) з обох списків {unique_list}")
print(f"Список повторень товарів в обох списках {duplicated_list}")

differences_list = []
for i in range(len(my_list)):
    if my_list[i] not in friend_list:
        differences_list.append(my_list[i])
print(f"Список різниці товарів між списками {differences_list}")
