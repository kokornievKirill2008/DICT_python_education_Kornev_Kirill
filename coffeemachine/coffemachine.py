class CoffeeMachine:
    def __init__(self):
        self.water = 400
        self.milk = 540
        self.coffee = 120
        self.cups = 9
        self.money = 550
        self.state = "main"

    def process(self, command):
        if self.state == "main":
            if command == "buy":
                self.state = "buy"
                print("1 - espresso, 2 - latte, 3 - cappuccino, back - main menu")
            elif command == "fill":
                self.state = "water"
                print("Write how many ml of water you want to add:")
            elif command == "take":
                print(f"I gave you {self.money}")
                self.money = 0
            elif command == "remaining":
                print("The coffee machine has:")
                print(f"{self.water} of water")
                print(f"{self.milk} of milk")
                print(f"{self.coffee} of coffee beans")
                print(f"{self.cups} of disposable cups")
                print(f"{self.money} of money")
            elif command == "exit":
                return False

        elif self.state == "buy":
            if command == "back":
                self.state = "main"
            else:
                recipes = {
                    "1": (250, 0, 16, 4),
                    "2": (350, 75, 20, 7),
                    "3": (200, 100, 12, 6)
                }

                if command in recipes:
                    w, m, c, price = recipes[command]

                    if self.water < w:
                        print("Sorry, not enough water!")
                    elif self.milk < m:
                        print("Sorry, not enough milk!")
                    elif self.coffee < c:
                        print("Sorry, not enough coffee beans!")
                    elif self.cups < 1:
                        print("Sorry, not enough disposable cups!")
                    else:
                        self.water -= w
                        self.milk -= m
                        self.coffee -= c
                        self.cups -= 1
                        self.money += price
                        print("I have enough resources, making you a coffee!")

                self.state = "main"

        elif self.state == "water":
            self.water += int(command)
            self.state = "milk"
            print("Write how many ml of milk you want to add:")

        elif self.state == "milk":
            self.milk += int(command)
            self.state = "coffee"
            print("Write how many grams of coffee beans you want to add:")

        elif self.state == "coffee":
            self.coffee += int(command)
            self.state = "cups"
            print("Write how many disposable cups you want to add:")

        elif self.state == "cups":
            self.cups += int(command)
            self.state = "main"

        return True


machine = CoffeeMachine()

while True:
    if machine.state == "main":
        command = input("Write action (buy, fill, take, remaining, exit):\n")
    else:
        command = input()

    if not machine.process(command):
        break