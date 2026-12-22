import string_utils


def main():
    text = input("Введіть текст ")
    text = string_utils.delete_punctuation(text)
    print(text)
    text = string_utils.vowel_calculate(text)
    print(text)
    is_palindrome = string_utils.check_palindrome(text)
    print(is_palindrome)


if __name__ == "__main__":
    main()
