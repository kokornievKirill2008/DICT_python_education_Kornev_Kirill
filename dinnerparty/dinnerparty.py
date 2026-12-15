import random

print("Enter the number of friends joining (including you):")

try:
    number_of_friends = int(input())

    if number_of_friends <= 0:
        print("No one is joining for the party")

    else:
        friends = {}

        print("Enter the name of every friend (including you), each on a new line:")

        for _ in range(number_of_friends):
            name = input()
            friends[name] = 0

        print("Enter the total amount:")
        total_amount = float(input())

        amount_per_person = round(
            total_amount / len(friends), 2
        )

        for name in friends:
            friends[name] = amount_per_person

        print('Do you want to use the "Who is lucky?" feature? Write Yes/No:')
        answer = input()

        if answer == "Yes":
            lucky_one = random.choice(list(friends.keys()))

            print(f"{lucky_one} is the lucky one!")

            amount_per_person = round(
                total_amount / (len(friends) - 1), 2
            )

            for name in friends:
                if name == lucky_one:
                    friends[name] = 0
                else:
                    friends[name] = amount_per_person

        else:
            print("No one is going to be lucky")

        print(friends)

except ValueError:
    print("No one is joining for the party")