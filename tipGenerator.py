from math import ceil, floor
from posixpath import split


def tipGenerator():
    """
    This function generates a tip for a meal.
    """
    # Ask the user for the bill amount and tip percentage
    bill = float(input("What is the bill amount? $"))
    split = int(input("How many ways do you want to split the bill? "))
    tip = int(input("What is the tip percentage?(10,12,15): "))

    # Compute the tip and total
    tip = bill * (tip / 100)
    total = (bill + tip)/split


    # Display the tip and total amounts
    print("The tip is $%.2f" tip)
    print("Each person should pay $%.2f" % total)

tipGenerator()