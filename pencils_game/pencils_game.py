import random

pencils = 0

while True:
    value = input("How many pencils would you like to use:\n")
    if not value.isdigit():
        print("The number of pencils should be numeric")
    elif int(value) <= 0:
        print("The number of pencils should be positive")
    else:
        pencils = int(value)
        break

while True:
    first = input("Who will be the first (John, Jack):\n")
    if first not in ("John", "Jack"):
        print("Choose between 'John' and 'Jack'")
    else:
        break

player = first
print("|" * pencils)

while pencils > 0:
    if player == "Jack":
        print("Jack's turn:")
        if pencils == 1:
            move = 1
        elif pencils % 4 == 0:
            move = 3
        elif pencils % 4 == 3:
            move = 2
        elif pencils % 4 == 2:
            move = 1
        else:
            move = random.randint(1, min(3, pencils))
        print(move)
    else:
        print("John's turn!")
        while True:
            move = input()
            if move not in ("1", "2", "3"):
                print("Possible values: '1', '2' or '3'")
            elif int(move) > pencils:
                print("Too many pencils were taken")
            else:
                move = int(move)
                break

    pencils -= move

    if pencils == 0:
        winner = "John" if player == "Jack" else "Jack"
        print(f"{winner} won!")
        break

    print("|" * pencils)
    player = "Jack" if player == "John" else "John"