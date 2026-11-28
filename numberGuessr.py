import random

number=random.randint(1,100)

def easy_level():
    global number
    lives=9
    print(f"You have {lives+1} attempts left.")
    guess=int(input("Guess a number between 1 and 100: "))
    still_guessing=True
    while still_guessing:
        if guess==number:
            print("You are amazing! Guessed Correctly!")
            print(f"The number to be guessed was {number}.")
            still_guessing=False
        elif guess>number:
            print("Too high!")
            lives-=1
            if lives==0:
                print(f"You have 1 attempt left.")
            else:
                print(f"You have {lives+1} attempts left.")
            guess=int(input("Guess again: "))
        elif guess<number:
            print("Too low!")
            lives-=1
            if lives==0:
                print(f"You have 1 attempt left.")
            else:
                print(f"You have {lives+1} attempts left.")
            guess=int(input("Guess again: "))
        if lives==0:
            print("You are out of lives! Game Over!")
            still_guessing=False
        

def hard_level():
    global number
    lives=4
    print(f"You have {lives+1} attempts left.")
    guess=int(input("Guess a number between 1 and 100: "))
    still_guessing=True
    while still_guessing:
        if guess==number:
            print("You are amazing! Guessed Correctly!")
            print(f"The number to be guessed was {number}.")
            still_guessing=False
        elif guess>number:
            print("Too high!")
            lives-=1
            if lives==0:
                print(f"You have 1 attempt left.")
            else:
                print(f"You have {lives+1} attempts left.")
            guess=int(input("Guess again: "))
        elif guess<number:
            print("Too low!")
            lives-=1
            if lives==0:
                print(f"You have 1 attempt left.")
            else:
                print(f"You have {lives+1} attempts left.")
            guess=int(input("Guess again: "))
        if lives==0:
            print("You are out of lives! Game Over!")
            still_guessing=False
        

def lets_play():
    print("Welcome to the Number Guesser!")
    print("Have fun and good luck!",end="\n\n")
    print("The number is between 1 and 100.", end="\n\n")
    choice=input("Choose a difficulty level: easy or hard: ").lower()
    print("\n")
    if choice=="easy":
        easy_level()
    elif choice=="hard":
        hard_level()
    else:
        print("Please choose a difficulty level: easy or hard.")
        lets_play()

lets_play()


        