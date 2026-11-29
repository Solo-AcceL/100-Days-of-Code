from art import *
from game_data import data
import random
import os
clear=lambda: os.system('cls')

# choice1=random.choice(data)
# choice2=random.choice(data)
# if choice1==choice2:
#     choice2=random.choice(data)

def details(choice):
    return f"{choice['name']} is a {choice['description']} from {choice['country']}."

def name(choice):
    return f"{choice['name']}"

def count_followers(choice):
    return choice['follower_count']

def compare(num1,num2):
    if num1>num2:
        return 1
    else: 
        return 0
    
def game(c1,c2):
    score=0
    guess=True
    details1=details(c1)
    details2=details(c2)
    while guess:
        print("Compare A: "+details1)
        print(vs)
        print("Against B: "+details2)
        print("\n")
        count1=count_followers(c1)
        count2=count_followers(c2)
        q=input("Who has more followers? Type 'A' or 'B' to compare: ").lower()
        if q=="a":
            c=compare(count1,count2)
            if c==1:
                guess=True
                score+=1
                name1=name(c1)
                print("Thats right! "+name1+" has more followers.")
                print(f"Your score is {score}")
                new_choice=random.choice(data)
                if new_choice==c1:
                    new_choice=random.choice(data)
                game(c1,new_choice)
            else:
                print("Sorry, That's wrong!! Better Luck next time.") 
                print(f"Final score is {score}")
            guess=False
        elif q=="b":
            c=compare(count1,count2)
            if c==0:
                guess=True
                score+=1
                name2=name(c2)
                print("Thats right! "+name2+" has more followers.")
                print(f"Your score is {score}")
                new_choice=random.choice(data)
                if new_choice==c2:
                    new_choice=random.choice(data)
                game(c2,new_choice)
            else:
                print("Sorry, That's wrong!! Better Luck next time.")
                print(f"Final score is {score}")
            guess=False
        else:
            print("Please enter 'A' or 'B' to compare.")
        

# game(choice1,choice2)
def play():
    print(logo)
    playing=True
    while playing:   
        choice1=random.choice(data)
        choice2=random.choice(data)
        if choice1==choice2:
            choice2=random.choice(data)
        ask=input("Do you want to play a game of higher or lower? (Y/N): ").lower()   
        if ask=="y":
            game(choice1,choice2)   
        else: 
            clear()
            print("Thank you for playing!")
            playing=False
        
play()

