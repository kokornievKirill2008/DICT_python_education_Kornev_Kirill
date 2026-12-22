
import random
from pathlib import Path

print("Enter your name:", end=" ")
name = input()

print(f"Hello, {name}")

rating = 0

rating_file = Path(__file__).resolve().parent / "rating.txt"

if rating_file.exists():
    with open(rating_file, "r") as file:
        for line in file:
            player = line.split()

            if len(player) == 2 and player[0] == name:
                rating = int(player[1])
                break

options_input = input()

if options_input == "":
    options = ["rock", "paper", "scissors"]
else:
    options = options_input.split(",")

print("Okay, let's start.")

while True:
    user = input()

    if user == "!exit":
        print("Bye!")
        break

    elif user == "!rating":
        print(f"Your rating: {rating}")

    elif user not in options:
        print("Invalid input")

    else:
        computer = random.choice(options)

        if user == computer:
            print(f"There is a draw ({computer})")
            rating += 50

        else:
            user_index = options.index(user)

            half = len(options) // 2

            losing_options = (
                options[user_index + 1:] +
                options[:user_index]
            )

            computer_wins = losing_options[:half]

            if computer in computer_wins:
                print(f"Sorry, but the computer chose {computer}")
            else:
                print(
                    f"Well done. The computer chose {computer} and failed"
                )
                rating += 100
