import random

def rockPaperScissors():
    player_choice = input("Rock, Paper, or Scissors? ").lower()
    computer_choice = random.choice(["rock", "paper", "scissors"])
    print("Computer: " + computer_choice)
    if player_choice == computer_choice:
        print("Tie!")
    elif player_choice == "rock":
        if computer_choice == "paper":
            print("You lose!")
        else:
            print("You win!")
    elif player_choice == "paper":
        if computer_choice == "scissors":
            print("You lose!")
        else:
            print("You win!")
    elif player_choice == "scissors":
        if computer_choice == "rock":
            print("You lose!")
        else:
            print("You win!")
    else:
        print("Invalid choice!")

rockPaperScissors()