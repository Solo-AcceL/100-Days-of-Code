MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


def is_resources(ingredients):
    for key, val in ingredients.items():
        if val >= resources[key]:
            print(f"Sorry, there is not enough {key}")
            return False
    return True


def process_coins():
    """Returns the total coins value inserted by the user"""
    print("Please insert money")
    total = int(input("How many quarters? "))*0.25
    total += int(input("How many dimes? ")) * 0.1
    total += int(input("How many nickels? ")) * 0.05
    total += int(input("How many pennies? ")) * 0.01
    return total


def is_transaction(money, cost):
    """Return true when payment is accepted and false if money is insufficient"""
    global profit
    if money >= cost:
        change = round(money - cost, 2)
        print(f"Here is your change back. ${change} returned")
        profit += cost
        return True
    else:
        print("Sorry that's not enough money. You can take your money back and try again when you're not poor anymore.")
        return False


def make_coffee(name, ingredients):
    for item in ingredients:
        resources[item] -= ingredients[item]
    print(f"Here is your {name.capitalize()}. ENJOY!!!")


on = True
while on:
    choice = input("What would you like? (Espresso, Latte, Cappucino): ").lower()
    if choice == "off":
        on = False
    elif choice == "report":
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}ml")
        print(f"Money: ${profit}")
    elif choice == 'espresso' or choice == 'latte' or choice == 'cappuccino':
        drink = MENU[choice]
        if is_resources(drink["ingredients"]):
            payment = process_coins()
            if is_transaction(payment, drink["cost"]):
                make_coffee(choice, drink["ingredients"])
    else:
        print("Enter the name of your drink correctly!!!")
