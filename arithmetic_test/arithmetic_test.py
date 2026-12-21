import random


def get_integer():
    while True:
        try:
            return int(input("> "))
        except ValueError:
            print("Incorrect format.")


def choose_level():
    while True:
        print("Which level do you want? Enter a number:")
        print("1 - simple operations with numbers 2-9")
        print("2 - integral squares of 11-29")

        level = get_integer()

        if level in [1, 2]:
            return level

        print("Incorrect format.")


def generate_task(level):
    if level == 1:
        num1 = random.randint(2, 9)
        num2 = random.randint(2, 9)
        operation = random.choice(["+", "-", "*"])

        print(f"{num1}{operation}{num2}")

        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        else:
            result = num1 * num2

    else:
        num1 = random.randint(11, 29)

        print(num1)
        result = num1 ** 2

    return result


def run_test(level):
    score = 0

    for _ in range(5):
        result = generate_task(level)

        answer = get_integer()

        if answer == result:
            print("Right!")
            score += 1
        else:
            print("Wrong!")

    print(f"Your mark is {score}/5.")

    return score


def save_result(level, score):
    level_description = {
        1: "simple operations with numbers 2-9",
        2: "integral squares of 11-29"
    }

    print("Would you like to save your result to the file?")
    print("Enter yes or no.")

    choice = input("> ").strip().lower()

    if choice in ["yes", "y"]:
        print("What is your name?")
        name = input("> ").strip()

        with open("results.txt", "a", encoding="utf-8") as file:
            file.write(
                f"{name}: {score}/5 in level {level} "
                f"({level_description[level]}).\n"
            )

        print('The results are saved in "results.txt".')


def main():
    level = choose_level()
    score = run_test(level)
    save_result(level, score)


if __name__ == "__main__":
    main()