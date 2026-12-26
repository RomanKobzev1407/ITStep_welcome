import snowflake
import string_utils


def main():
    text = input("Введіть текст ")
    text = string_utils.delete_punctuation(text)
    print(text)
    count = string_utils.vowel_calculate(text)
    print(f"Кількість голосних у тексті = {count}")
    is_palindrome = string_utils.check_palindrome(text)
    if is_palindrome:
        print("Цей текст є паліндромом")
    else:
        print("Цей текст не є паліндромом")

    snowflake.create_snowflake(filename="snowflakes/snowflake1.png", style="diamond")
    snowflake.create_snowflake(
        filename="snowflakes/snowflake2.png", style="lace", tip="dot", core=None
    )
    snowflake.create_snowflake(
        filename="snowflakes/snowflake3.png",
        style="classic",
        tip="hexagon",
        core="plate",
    )


if __name__ == "__main__":
    main()
