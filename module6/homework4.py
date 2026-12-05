# Завдання 1
# text = input("Введіть слова через пробіл: ")
# words = text.split()
# count_words = int(input("Введіть число: "))
# words.sort()
# print(words[:count_words])

# Завдання 2
text = input("Введіть слова через пробіл: ")

words = text.split()
print(words)
emails = []

for word in words:
    temp_list = [word, "@gmail.com"]
    email = "".join(temp_list)
    emails.append(email)

print(emails)
