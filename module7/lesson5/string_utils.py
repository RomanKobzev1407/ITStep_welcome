def delete_punctuation(text: str) -> str:
    for item in text:
        if item in ",.?!;:":
            text = text.replace(item, "")

    return text


def vowel_calculate(text: str) -> str:
    vowels = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]
    count_vowels = 0
    for item in text:
        if item in vowels:
            count_vowels += 1
    return count_vowels


def check_palindrome(text: str) -> bool:
    text = delete_punctuation(text)
    for item in text:
        if item in " ":
            text = text.replace(item, "")
    reversed_text = text[::-1]
    if text == reversed_text:
        return True
    return False


def main():
    text = delete_punctuation("what is that? I don't know.")
    print(text)
    text = vowel_calculate("what is that? I don't know.")
    print(text)
    result = check_palindrome("do,..!?:;od ")
    print(result)


if __name__ == "__main__":
    main()
